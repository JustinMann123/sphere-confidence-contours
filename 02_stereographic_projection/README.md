# 02 Stereographic projection contouring

![Add files via upload](figures/Stere_proj.png)


This folder holds the second approach: the sphere is flattened onto a plane, contoured with matplotlib's tricontour algorithm. The contour lines lat lon are sampled and wrapped back onto the sphere. 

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
   

## How it works

### 1. Input data
The input is an array of latitude, longitude and pdf for each of 10^7 points on the Fibonacci lattice. Additional input is required from the user to define the confidence levels they are interested in, e.g. 95% and 80%. In pole space, latitude and longitude are the pole position. In directional space, inclination and declination, however, this example will work in both pole space and directional space. For this workbook, we have used lat and lon to represent inclination and declination, respectively. 

### 2. Confidence levels to thresholds

The goal was to have the user easily define the target confidence levels they want to contour. This can be achieved by definng the number of levels and C% they are interested in 

(probability_levels = (
    np.array([0.7, 0.9])
) (Note: user can add as many levels as they desire) 

Given the probability level, the respective pdf value must also be found (i.e., probability level (C% of 0.9 = pdf value of 0.004) To do this, the pdf values are sorted from highest to lowest and added up one at a time, starting from the highest pdf value (important for steps below to capture e.g. 90% not 10%). Each running total is divided by the sum of all pdf values, giving a fraction of the total probability (0 - 1). The threshold is the pdf value at which this fraction first reaches the confidence level, e.g. 0.9 for a 90% region. Every point with a pdf at or above the threshold lies inside the region.   

### 3. Filtering pins far from the line

Contouring all 10^7 point matplotlib's tricontour algorithm is slow and uses a large amount of memory, although most pins lie far from any contour line. Therefore, pins well outside the region of interest are removed before contouring. To accomplish this, Pins with a pdf below 0.2 times the lowest threshold (`pdf >= 0.1 * min(contour_levels)`) lie well outside every contour line and are removed. 

The remaining pins are then unwrapped onto a flat plane, in this case, with a stereographic projection Proj(proj="stere", lat= 0 (degrees), lon= 100 (degrees), R=1). The whole sphere fits on one plane, except the single point directly opposite the centre of the projection. The centre must therefore be placed where the opposite side of the sphere holds no data (see Choosing the centre).

*Figure 1. Effect of filtering on `Unimodal_data` at the 95% confidence level, shown on a stereographic projection centred at 0 latitude, 100 longitude.*

### 4. Sampling the tricontour lat/lon 


## Choice of projection
There are three choices of projections that can be used, each with a varying result of accuracy (depending on the pins' results?)

The stereographic projection was chosen because it keeps circles on the sphere as circles on the plane. 

## Choosing the centre

The point opposite the centre is sent to infinity, so the centre must be placed where the opposite side of the sphere holds no data. For a single region, the centre is placed on the peak. For two opposite regions, such as normal and reversed poles, it is placed on the equator, 90° from both. When the centre was placed opposite a region, the line was up to 2° off.

## Results

When tested against a Fisher distribution with an exactly known contour (10^5 points, 95%), the mean error was 0.007° and the biggest error 0.018°, the same as meander. Further, with 10^6 points the stereographic lines lay within 0.0005° of meander's.

## Limitations

- A centre point must be chosen so that no region lies near the opposite side of the sphere.
- The stereographic projection enlarges areas strongly towards the edge of the plane, although shapes are preserved.
- Triangle edges are straight on the plane rather than along the sphere, which adds a very small error.

## Notebook

| Notebook | What it does |
|---|---|
| `stereographic_projection_contouring.ipynb` | unwraps, contours and wraps back the data, then plots the contours |

## Figures

Figures produced by the notebook are in `figures/`.

## References

- Hunter, J. D. (2007). Matplotlib: a 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
- pyproj: Python interface to PROJ. https://pyproj4.github.io/pyproj/
- Tauxe, L., et al. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.
