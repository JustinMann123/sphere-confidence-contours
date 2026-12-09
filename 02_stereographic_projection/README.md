# 02 Stereographic projection & Tricontour contouring

![Add files via upload](figures/Stere_proj.png)


This folder holds the second approach: the sphere is flattened onto a plane, contoured with matplotlib's tricontour algorithm. The contour lines lat lon are sampled and wrapped back onto the sphere. 

## Summary
Confidence regions for palaeomagnetic data can be built from any user-defined distribution and transformed between directional space and pole space (Heslop and Roberts, in prep.). The resulting regions may be elongated or curved, cover a pole or split into separate regions such as normal and reversed polarity. This work develops and tests the final steps of Heslop and Roberts (in prep.) workflow. The goal is to find the boundary can contour each confidence region so that it can be plotted. The distribution is scored on an equal-area Fibonacci lattice, and the confidence levels listed by the user are converted to pdf thresholds. Three approaches were compared: polar angle sorting, contouring on a flat projection (Stereographic & Tricontour contouring), and marching triangles (Meander contouring)directly on the sphere using the meander package. The stereographic & Tricontour approach was adopted, as it works at the poles and across the longitude boundary, and separates any number of regions without being told how many exist. Each method was tested against a Fisher distribution with an exactly known contour, both visually and by counting the lattice points inside each line. 


## Introduction to Stereographic & Tricontour contouring

The Stereographic & Tricontour contouring approach aims to trace the boundaries of any distribution set out by the approach outlined by (Heslop and Roberts, in prep.) Following these methods, this approach aims to be able to plot contour lines for both direction and pole space, with five main aims: to trace closed lines at the threshold for any confidence level, find any number of separate regions, work at the poles and across 0°/360°, interpolate the exact boundary between points, and finally return latitude and longitude that PmagPy can plot on a stereonet. The stereographic projection approach aims to trace the same confidence region boundaries as the meandering triangles approach, by first flattening the sphere so that a standard two-dimensional contouring tool can be used. The pins are projected onto a flat plane using a stereographic projection, centred so that the point opposite the centre holds no data. The contour lines are then found using Matplotlib's tricontour function. First, the projected pins are joined into a mesh of triangles using a Delaunay triangulation. Each triangle with corners both above and below the threshold must contain part of the contour, and the points where the contour crosses its edges are found by linear interpolation between the pdf values of the pins, measured on the flat plane. These crossing points are then joined from one triangle to the next to form lines. As the plane has an outer edge, lines that reach it are left open, while lines inside close into loops. Each line is converted back to latitude and longitude by running the projection in reverse, and plotted on a stereonet.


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

![Add files via upload](figures/stere_filt_cont.png)

Figure 1. Effect of filtering on `Bimodal_data` and contouring with tricontour shown in red at the 95% and 80% confidence levels. Plot shown on a stereographic projection centred at 0 latitude, 100 longitude. Data used (Bimodal_data)

### 4. Sampling the tricontour lat/lon 

Tricontour returns each contour line as a set of points in flat x, y coordinates, stored by confidence level and by line. each line generated by Tricontour is converted back to lat/lon by doing the inverse of the projection outlined in the step above (net(piece[:, 0], piece[:, 1], inverse=True). Longitude is then changed from -180° to 180° to 0° to 360° (`% 360`) to match the lattice ( (proj="stere".... changed it from 180° to  -180° to  360° to 0° so we need it back for the pmagpy plotting)


### 5. Plotting
All plotting uses tested functions from PmagPy (Tauxe L, et al. 2016). The empty stereonet net is drawn with ipmag.plot_net. Each contour point is projected onto the net with pmag.dimap, with longitude = declination and latitude = inclination. Points in the lower hemisphere are drawn solid and those in the upper hemisphere dashed. The plotting code was written with the assistance of Claude (Anthropic), guided by PmagPylot (Heslop, 2026) (See figure 2).

![Add files via upload](figures/plot_stere.png)

Figure 2. Plotting the sampled tricontour lat/lon on a stereonet. Data used (Bimodal_data)

## Choosing the centre

The most critical step in this method is choosing the centre of the projection, which is the point on the sphere that the plane is unwrapped around. The stereographic projection sends the antipode to infinity; therefore, it cannot be placed on the plane. Due to the unwrapping process, the stretch between neighbouring pins increases with distance from the centre and becomes large near the antipode. As a result, contour lines near the antipode will be shifted from their true position. Therefore, the centre must be placed so that every contour lies as far as possible from the antipode. While this is simple for a unimodal scenario, in a bimodal example a centre point must be carefully selected. 

## Testing
To test the accuracy of the code, two tests were implemented, both visual and quantitative (to still be completed). The visual test aimed to act as a quick verification by comparing a known contour to the one created by Tricontour, while the quantitative test aimed to compare the number of pins or points inside a single confidence region (95%). By defining the total points (each representing an equal area) within the confidence region contoured by the meander algorithm vs. the number of an exactly known Fisher distribution

**Test 1** 
Using the same plotting functions and processes mentioned above, we were able to compare the two contours on a stereonet. To achieve a known simple contour, we gathered a range of pdf points within 1% of the earlier defined probability levels ((pdf_all >= 0.99 * probability levels  0.8, 0.95) & (pdf_all <= 1.01 * probability levels 0.8, 0.95)). The resulting pdf points and their respective lat and lon were plotted as individual points (scatter) against the contour line produced from the meander. Comparing the two, we determined that the two contours followed each other closely around its whole length, showing no visible gaps as seen in Figure 2. 

![Add files via upload](figures/tricont_test.png)
Figure 3: Visual test to demonstrate working code by comparing range of points and Tricontour contours for 95% and 80% confidence levels. Data used (Bimodal_data). 

**Computational expense test** 
Using Scalene, a CPU, GPU, and memory profiler for Python, we looked to determine the percetge of time and memory required to run the contour script on the Bimodal_data. These results not only will be considered as apart of the final determination of which script will be used, but also to be used a method for testing further optimisation. (Note: Claude 5.5 Anthropic wrote the testing script)

![Add files via upload](figures/planar_comp_report.png)

Table 1: Table showing the % of time and peak memory required to run the script.

 **Computational expense test results**
The full execution of the contouring script reached a peak memory of 1251MB MB, with the two main bottlenecks being the importing of the dataset and the Tricotour algorithm. The algorithm took up 45.3% of the time required to run, with a peak memory of 603 MB. This is comparable to that of the 03_meander and the meandering triangles algorithm, with a peak of 639MB. 

## Limitations
- The stereographic projection stretches the sphere by an increasing amount with distance from the chosen centre, with the point directly opposite the centre sent to infinity. As a result, the space between neighbouring pins is stretched unevenly. To conceptualise this, one end of each triangle edge is stretched more than the other. Tricontour places each contour point by linear interpolation between the pdf values of two pins, which gives the correct distance along the edge. However, this distance is measured on the stretched plane, so when the line is wrapped back onto the sphere, the point is shifted. This shift is negligible for contours near the centre, but grows as a contour approaches the point opposite the centre. Therefore, the centre must be chosen so that no contour lies near the opposite point, which requires knowing where the regions are before contouring. For a unimodal scenario, the safest spot to select a centre would be the peak pdf as this would mean the least amount of distortion between pins. However, doing this for a bimodal distribution could mean that for a given peak PDF value in the northern hemisphere, the southern hemisphere confidence region will be closer to the antipode and therefore have greater distortion. 


## References
- Heslop, D. (2026). PmagPylot. https://github.com/dave-heslop74/PmagPylot
- IceCube Collaboration (WIPAC). skyreader v1.6.3. https://github.com/icecube/skyreader
- Tauxe, L., et al. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.
