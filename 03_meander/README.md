# 03 Meander: confidence-region contours on a sphere

## Summary

Confidence regions for palaeomagnetic data can be built from any user-defined distribution and transformed between directional space and pole space (Heslop and Roberts, in prep.). The resulting regions are therefore not restricted to circles. They may be elongated or curved, cover a pole, cross the 0°/360° longitude boundary, or split into separate parts such as normal and reversed polarity. This work develops and tests the final step of that workflow, which traces the boundary of each confidence region so that it can be plotted. The distribution is scored on an equal-area Fibonacci lattice, and the confidence levels listed by the user are converted to pdf thresholds. Three approaches were compared: polar angle sorting, contouring on a flat projection, and marching triangles directly on the sphere using the meander package. The meander approach was adopted, as it needs no projection, works at the poles and across the longitude boundary, and separates any number of regions without being told how many exist. Each method was tested against a Fisher distribution with an exactly known contour, both visually and by counting the lattice points inside each line. Meander placed the 95% line on average 0.007° from the true line with 100,000 points, and 0.003° with 1,000,000 points. Further, the region it enclosed held 95.00% of the probability, with only 4 of 1,000,000 points lying between the traced and true lines. In comparison, polar angle sorting placed the line on average 0.37° inside the true boundary, while the flat projection matched meander but depended on the choice of projection centre. The final lines are plotted on a PmagPy stereonet and saved as latitude and longitude.

## Whats in this folder

| File | What it is |
|---|---|
| [`meander_contouring.ipynb`](meander_contouring.ipynb) | The notebook: loads the data, finds the cutoffs, runs meander and plots the stereonet |
| [`figures/`](figures/) | Figures used in this README |
| [`../data/`](../data/) | Test data and the Fisher test files |

## What we have and what we need

### What we have

The confidence region is defined in the following steps (Heslop and Roberts, in prep.):

1. Create about 10^7 approximately evenly spaced locations on the sphere using a Fibonacci lattice (González, 2010).
2. Transform the locations to declinations and inclinations using the change-of-variables transform or its inverse.
3. Determine the directional pdf, f_D, for each direction from the distribution of interest e.g. Fisher.
4. Determine the pole pdf, f_VGP, for each corresponding pole position.
5. Find the probability mass of each pole position. As the lattice is equal-area, each point covers the same area, 4π/N.
6. Sort the probability masses into descending order, and sort the f_VGP values into the same order.
7. Find the index, i, where the cumulative sum of the probability mass reaches C/100. The sorted f_VGP value at index i is the pdf threshold of the C% confidence region.

The result is the latitude, longitude and a probability density function at every point, and a threshold for each confidence level.

### What we need

The steps mentioned above define a threshold that shows which points lie inside the C% region. However, this does not define the exact boundary of the region. The points above the threshold are a scattered set of points, each with an assigned pdf value. These points are unordered, so they cannot simply be joined into a line directly. Furthermore, no point lies exactly on the threshold, so the boundary of the confidence region lies somewhere between a two points with differing PDF values. We must also consider that the region may be split into separate parts, such as normal and reversed poles, and it may cover a pole or cross the equator.

To be able to plot one or many defined confidence regions, the boundary must be traced as ordered, interpolated, and closed lines. The method needs to:

1. trace a closed line at the threshold for any confidence level;
2. find any number of separate regions
3. work at the poles and across 0°/360°
4. interpolate the exact boundary between points
5. return latitude and longitude that PmagPy can plot on a stereonet. 
   
## Method overview


*Figure 1. Workflow. Percentages are converted to cutoffs, pins far from the cutoffs are removed, the remaining pins are triangulated on the sphere, the contour is traced through the triangles; and the lines are plotted on a stereonet.*

Each step is described below in the order it runs.

## How it works

### 1. Input data
The input is an array of latitude, longitude and pdf for each of 10^7 points on the Fibonacci lattice. Additional input is required from the user to define the confidence levels they are interested in, e.g. 95% and 80%. In pole space, latitude and longitude are the pole position. In directional space, inclination and declination, however, this example will work in both pole space and directional space. For this workbook, we have used lat and lon to represent inclination and declination, respectively. 

### 2. Confidence levels to thresholds

The goal was to have the user easily define the target confidence levels they want to contour. This can be achived by definng the number of levels and C% they are interested in 

(probability_levels = (
    np.array([0.7, 0.9])
) (Note: user can add as many levels as they desire) 
Given the probability level, the respective pdf value must also be found (i.e., probability level (C% of 0.9 = pdf value of 0.004) To do this, the pdf values are sorted from highest to lowest and added up one at a time, starting from the highest pdf value (important for steps below to capture e.g. 90% not 10%). Each running total is divided by the sum of all pdf values, giving a fraction of the total probability (0 - 1). The threshold is the pdf value at which this fraction first reaches the confidence level, e.g. 0.9 for a 90% region. Every point with a pdf at or above the threshold lies inside the region.   

### 3. Filtering pins far from the line
Due to the number of points and the algorithm used to interpolate and contour a single or multiple boundaries, the program is unnecessarily computationally expensive. Therefore, Filtering was implemented to remove pins outside a range surrounding the desired threshold. 

To accomplish this, Pins with a pdf below 0.2 times the lowest threshold (`pdf >= 0.1 * min(contour_levels)`) lie well outside every contour line and are removed. For a single region at the 95% confidence level(using 'example_data'), this removes 93.5% of the pins, so meander only triangulates about 1 in 45 of the original pins (see Figure 1). A margin below the threshold is kept, as each contour line runs between a pin above and a pin below the threshold. Further, removing pins above 1.2 times the highest threshold was also tested. This removed only an additional 3.9% of pins 97.4% in total (See Figure 1).

![Meander filter example](figures/Meadner%20filter.png)
*Figure 1. Effect of PDF threshold filtering on `example_data` at the 95% confidence level, comparing the lattice with pins retained after applying the lower cutoff and both lower and upper cutoffs.*

### 4. Tracing the contours

The remaining filtered points and all thresholds are passed to meander's `spherical_contours` in a single call, so the triangles are built only once. However, the meander algorithm requires points to be represented in radians, accounting for the change to colatitude. For each threshold, meander returns one closed loop of points per region. An example of this is shown in Figure 2, where a bimodal example was used with two threshold values (95% & 80%) (See how the meander algorithm works below)

![Bimodal contour on a plane](figures/Bimodal%20contour.png)

*Figure 2. Confidence contours for a bimodal spherical distribution (two_poles_data).*


### 5. Converting, saving and plotting

Meander returns colatitude and longitude in radians, which are converted to latitude and longitude in degrees, with longitude from 0° to 360°. Each loop is saved to CSV with its confidence level and loop number (adapted from skyreader `_save_contours`, `plot.py` lines 887 to 918). The loops are plotted on an equal-area net with PmagPy (`ipmag.plot_net` and `pmag.dimap`; Tauxe et al., 2016), with the lower hemisphere drawn solid and the upper hemisphere dashed.


### 6. Testing against a known distribution




## How the meander algorithm works


### Triangulating the sphere


### Finding the triangles the line passes through


### Joining the pieces into lines


### Placing the points


## Source and credibility 

The contouring is done by meander v0.0.3 (Austin Schneider, IceCube; LGPL-3.0). IceCube uses the same function for neutrino confidence regions in skyreader v1.6.3 (`plot.py`, lines 339 and 362 to 366). The functions used are in `meander/contour_compute.py`:


## Testing against a known answer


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

- Points are placed by linear interpolation, so accuracy is limited by the pin spacing.
- Triangulating all 10^7 pins without filtering is computationally expensive. With filtering, the step can still be slow but is an improvement.
- The input must be equal-area; a regular latitude-longitude grid gives incorrect percentages.
- A region only a few pins wide can break the removal step.

## How to run

```
%pip install numpy pandas matplotlib meander pmagpy
```

## References

- Barber, C. B., Dobkin, D. P., & Huhdanpaa, H. (1996). The Quickhull algorithm for convex hulls. *ACM Transactions on Mathematical Software*, 22(4), 469–483.
- Fisher, R. A. (1953). Dispersion on a sphere. *Proceedings of the Royal Society of London A*, 217, 295–305.
- González, Á. (2010). Measurement of areas on a sphere using Fibonacci and latitude–longitude lattices. *Mathematical Geosciences*, 42, 49–64.
- Heslop, D. (2026). PmagPylot. https://github.com/dave-heslop74/PmagPylot
- IceCube Collaboration (WIPAC). skyreader v1.6.3. https://github.com/icecube/skyreader
- Schneider, A. meander v0.0.3. https://github.com/austinschneider/meander
- Tauxe, L., et al. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.
- Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.

