# 03 Meander: confidence-region contours on a sphere

## Summary

This folder contains the final method for contouring confidence regions of a probability density function (pdf) on a sphere. The input is latitude, longitude and pdf on an equal-area Fibonacci lattice, plus the percentages the user wants (e.g. 95%). Each percentage is converted to a pdf cutoff, and the contour is traced with the meander package using marching triangles directly on the sphere. The closed lines are plotted on a PmagPy stereonet and saved to CSV. Against an exactly known Fisher contour, the mean error was 0.007° with 100,000 points.

## Files in this folder

| File | What it is |
|---|---|
| [`meander_contouring.ipynb`](meander_contouring.ipynb) | The notebook: loads the data, finds the cutoffs, runs meander and plots the stereonet |
| [`figures/`](figures/) | Figures used in this README |
| [`../data/`](../data/) | Test data and the Fisher test files |

## What we have and what we need

The pdf is supplied as up to 10^7 points (pins) on a Fibonacci lattice (González, 2010), each holding a pdf value from David Heslop's code. Because the lattice is equal-area, every pin represents the same area of the sphere. From this, the method needs to:

1. draw a line at any percentage the user asks for;
2. handle any number of separate regions, such as normal and reversed poles;
3. work at the poles and across the 0°/360° longitude boundary;
4. return latitude and longitude that PmagPy can plot.

## Method overview

![Figure 1](figures/fig1_pipeline.png)

*Figure 1. Workflow. Percentages are converted to cutoffs, pins far from the cutoffs are removed, the remaining pins are triangulated on the sphere, the contour is traced through the triangles, and the lines are plotted on a stereonet.*

Each step is described below in the order it runs.

## How it works

### 1. Percentages to cutoffs

The pdf values are sorted from highest to lowest and a running total is kept. The cutoff for a percentage p is the pdf value where the running total first reaches p. This is valid because each pin covers the same area. The code is adapted from IceCube skyreader (`handle_map_data.py`, lines 219 to 229), with `/ np.sum(pdf)` added because the pdf here is per steradian.

### 2. Removing pins far from the line

Pins with a pdf below 0.2 times the lowest cutoff are removed, which drops 83 to 99% of the pins in the test files. A contour line always runs between a pin above and a pin below the cutoff, so a margin below the lowest cutoff is kept. No upper limit is used, as it removed only 0 to 7% of pins and risked removing pins the line needs.

### 3. Triangulating the sphere

meander converts each pin to an x, y, z point and builds the convex hull of these points with `scipy.spatial.ConvexHull` (Qhull; Barber et al., 1996). The faces of the hull are triangles that sit on the sphere itself. Additionally, as no flat map is used, there is no seam at 0°/360° and no distortion at the poles.

### 4. Finding the triangles the line passes through

For each triangle and each cutoff, every corner is marked as above or below the cutoff. If all three corners are on the same side, the line does not pass through that triangle and it is skipped. Otherwise, exactly two edges of the triangle cross the cutoff, and both are recorded.

### 5. Joining the pieces and starting new lines

This step (`connect_line_segments`) turns the crossed edges into ordered lines. Each crossing triangle links its two crossed edges, and neighbouring triangles share an edge. The code walks from triangle to triangle through shared edges until it returns to its start, which closes one loop. Any crossed edges left over must belong to a separate line, so a new loop is started, and this repeats until every edge is used. As a result, normal and reversed poles produce two separate loops without the number of regions being given in advance (Figure 2). Further, the order comes from which triangles touch, not from distances or bearings, so curved shapes are joined correctly. An open line only occurs if too many pins were removed in step 2.

![Figure 2](figures/fig2_two_regions.png)

*Figure 2. Two separate 95% loops traced on a two-region test file. Lower hemisphere solid, upper hemisphere dashed.*

### 6. Placing the points

On each crossed edge, the point is placed a fraction x = (cutoff - pdf_low) / (pdf_high - pdf_low) of the way from the lower pin to the higher pin, on the straight line between them, and then projected back onto the sphere. meander returns colatitude and longitude in radians. These are converted to degrees, saved to CSV (adapted from skyreader `_save_contours`, `plot.py` lines 887 to 918) and plotted with PmagPy (Tauxe et al., 2016).

## Source and credit

The contouring is done by meander v0.0.3 (Austin Schneider, IceCube; LGPL-3.0), installed with pip rather than copied, so this repository's BSD-3 licence is unaffected. IceCube uses the same function for neutrino confidence regions in skyreader v1.6.3 (`plot.py`, lines 339 and 362 to 366). The functions used are in `meander/contour_compute.py`:

| Step | Function | Lines |
|---|---|---|
| Entry point | `spherical_contours` | 301 to 306 |
| Triangulation | `_compute_spherical_simplices` | 193 to 197 |
| Above/below check | `_simplex_intersections` | 96 to 109 |
| Joining into loops | `connect_line_segments` | 4 to 69 |
| Placing points | `_spherical_geodesic` | 125 to 135 |

This work adds the percentage input, the pin removal step and the PmagPy plotting.

## Testing against a known answer

The method was tested on a Fisher distribution (Fisher, 1953), whose contours are circles of exactly known radius. The pdf comes from `scipy.stats.vonmises_fisher` (Virtanen et al., 2020) and the true radius from the equations in PmagPy's `pmag.fshdev`. The test files and generator are in `data/`. The error of each point is its angle from the mean minus the true radius, so a positive bias means the line was drawn too large.

| File | Regions | % | Pins | Mean error (°) | Max error (°) | Bias (°) |
|---|---|---|---|---|---|---|
| fisher_one | 1 | 95 | 100,000 | 0.007 | 0.018 | +0.007 |
| fisher_one | 1 | 68 | 100,000 | 0.006 | 0.012 | -0.006 |
| fisher_two | 2 | 95 | 100,000 | 0.003 | 0.014 | +0.003 |
| fisher_two | 2 | 68 | 100,000 | 0.009 | 0.015 | -0.009 |
| fisher_one | 1 | 95 | 1,000,000 | 0.003 | 0.004 | +0.003 |
| fisher_one | 1 | 68 | 1,000,000 | 0.002 | 0.002 | -0.002 |

![Figure 3](figures/fig3_fisher_test.png)

*Figure 3. Meander's 95% line (black) over the exact Fisher contour (red dashed).*

All lines were closed and the correct number of regions was found. The errors are about 100 times smaller than the pin spacing (0.64° for 100,000 pins) and fall as pins are added. For comparison, the planar projection method (folder 02) gave similar errors, while polar angle sorting (folder 01) placed the 95% line 0.37° inside the true line on average.

## Limitations

- One cutoff is shared across the sphere. With two regions, both together hold p, not p each.
- Points are placed by linear interpolation, so accuracy is limited by the pin spacing.
- Triangulating all 10^7 pins without the removal step is slow.
- The input must be equal-area; a regular latitude-longitude grid gives incorrect percentages.
- A region only a few pins wide can break the removal step.

## How to run

```
%pip install numpy pandas matplotlib meander pmagpy
```

Open `meander_contouring.ipynb`, set the file path and `probability_levels`, then use Kernel → Restart & Run All. The outputs are the stereonet figure and `contours.csv` (probability, line, lat, lon). Tested with Python 3.14, meander 0.0.3 and PmagPy 4.6.0.

## References

- Barber, C. B., Dobkin, D. P., & Huhdanpaa, H. (1996). The Quickhull algorithm for convex hulls. *ACM Transactions on Mathematical Software*, 22(4), 469–483.
- Fisher, R. A. (1953). Dispersion on a sphere. *Proceedings of the Royal Society of London A*, 217, 295–305.
- González, Á. (2010). Measurement of areas on a sphere using Fibonacci and latitude–longitude lattices. *Mathematical Geosciences*, 42, 49–64.
- Heslop, D. (2026). PmagPylot. https://github.com/dave-heslop74/PmagPylot
- IceCube Collaboration (WIPAC). skyreader v1.6.3. https://github.com/icecube/skyreader
- Schneider, A. meander v0.0.3. https://github.com/austinschneider/meander
- Tauxe, L., et al. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.
- Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.

## AI use

Claude (Anthropic) was used to locate the relevant parts of the skyreader and meander source code, to help write and comment the notebook cells, and to build the Fisher test files. All results were checked against the exact test answer.
