# 02 Stereographic projection contouring

![Add files via upload](figures/Stere_proj.png)


This folder holds the second approach: the sphere is flattened onto a plane, contoured with matplotlib's tricontour algorithm. The contour lines lat lon are sampled and wrapped back onto the sphere. 

## Summary
Confidence regions for palaeomagnetic data can be built from any user-defined distribution and transformed between directional space and pole space (Heslop and Roberts, in prep.). The resulting regions may be elongated or curved, cover a pole or split into separate regions such as normal and reversed polarity. This work develops and tests the final steps of Heslop and Roberts (in prep.) workflow. The goal is to find the boundary can contour each confidence region so that it can be plotted. The distribution is scored on an equal-area Fibonacci lattice, and the confidence levels listed by the user are converted to pdf thresholds. Three approaches were compared: polar angle sorting, contouring on a flat projection, and marching triangles directly on the sphere using the meander package. The meander approach was adopted, as it needs no projection, works at the poles and across the longitude boundary, and separates any number of regions without being told how many exist. Each method was tested against a Fisher distribution with an exactly known contour, both visually and by counting the lattice points inside each line. Meander placed the 95% line on  ..... write up test results...... 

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

### 3. Filtering pins and unwrapping

Contouring all 10^7 point matplotlib's tricontour algorithm is slow and uses a large amount of memory, although most pins lie far from any contour line. Therefore, pins well outside the region of interest are removed before contouring. To accomplish this, Pins with a pdf below 0.2 times the lowest threshold (`pdf >= 0.1 * min(contour_levels)`) lie well outside every contour line and are removed. 

The remaining pins are then unwrapped onto a flat plane, in this case, with a stereographic projection Proj(proj="stere", lat= 0 (degrees), lon= 100 (degrees), R=1). The whole sphere fits on one plane, except the single point directly opposite the centre of the projection. The centre must therefore be placed where the opposite side of the sphere holds no data (see Choosing the centre).


![Add files via upload](figures/Filter_stere_proj.png)

*Figure 1. Effect of filtering on `Unimodal_data` at the 95% confidence level, shown on a stereographic projection centred at 0 latitude, 100 longitude.*

### 4. Sampling the tricontour lat/lon 

Tricontour returns each contour line as a set of points in flat x, y coordinates, stored by confidence level and by line. each line generated by Tricontour is converted back to lat/lon by doing the inverse of the projection outlined in the step above (net(piece[:, 0], piece[:, 1], inverse=True). Longitude is then changed from -180° to 180° to 0° to 360° (`% 360`) to match the lattice ( (proj="stere".... changed it from 180° to  -180° to  360° to 0° so we need it back for the pmagpy plotting)


### 5. Plotting
All plotting uses tested functions from PmagPy (Tauxe L, et al. 2016). The empty stereonet net is drawn with ipmag.plot_net. Each contour point is projected onto the net with pmag.dimap, with longitude = declination and latitude = inclination. Each loop is drawn by joining consecutive points. Points in the lower hemisphere are drawn solid and those in the upper hemisphere dashed. The plotting code was written with the assistance of Claude (Anthropic), guided by PmagPylot (Heslop, 2026).


## Choice of projection
There are three choices of projections that can be used, each with a varying result of accuracy (depending on the pins' results?)



## Choosing the centre

The point opposite the centre is sent to infinity, so the centre must be placed where the opposite side of the sphere holds no data within the desired confidence region. 

## Results

TBD

## Limitations

TBD 


## References
- Heslop, D. (2026). PmagPylot. https://github.com/dave-heslop74/PmagPylot
- IceCube Collaboration (WIPAC). skyreader v1.6.3. https://github.com/icecube/skyreader
- Tauxe, L., et al. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.
