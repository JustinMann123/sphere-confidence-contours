# 03 Meander: confidence-region contours on a sphere
![Add files via upload](figures/meandering_traingles.png)
## Summary

Confidence regions for palaeomagnetic data can be built from any user-defined distribution and transformed between directional space and pole space (Heslop et al., in prep.). The resulting regions may be elongated or curved, cover a pole or split into separate regions such as normal and reversed polarity. This work develops and tests the final steps of Heslop and Roberts (in prep.) workflow. The goal is to find the boundary can contour each confidence region so that it can be plotted. The distribution is scored on an equal-area Fibonacci lattice, and the confidence levels listed by the user are converted to pdf thresholds. Three approaches were compared: polar angle sorting, contouring on a flat projection, and marching triangles directly on the sphere using the meander package. The meander approach was adopted, as it needs no projection, works at the poles and across the longitude boundary, and separates any number of regions without being told how many exist. Each method was tested against a Fisher distribution with an exactly known contour, both visually and by counting the lattice points inside each line. Meander placed the 95% line on  ..... write up test results...


## Introduction to Meandering Triangles 

The meandering triangles approach aims to trace the boundaries of any distribution set out by the approach outlined by (Heslop and Roberts, in prep.) 
Following these methods, this approach aims to be able to plot contour lines for both direction and pole space, with five main aims: to trace closed lines at the threshold for any confidence level, find any number of separate regions, work at the poles and across 0°/360°, interpolate the exact boundary between points, and finally return latitude and longitude that PmagPy can plot on a stereonet. By using the meandering triangle approach set out by Schneider, 2019). This algorithm works directly on the surface of the sphere so that no projection is required. On the sphere, a gridded triangular mesh similar to that of a Delaunay triangulation is created. Each triangle with corners both above and below the threshold must contain part of the contour, and the points where the contour crosses its edges are found by linear interpolation between the pdf values of the pins. The result of the algorithm returns a list for each of the designated confidence levels and what region (bimodal, for example) and an entry and exit location (where the contour will be plotted in radians) on each triangle. With this, we can plot each contour on a stereonet. 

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

(To be supplied by Heslop)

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

The goal was to have the user easily define the target confidence levels they want to contour. This can be achived by definng the number of levels and C% they are interested in 

(probability_levels = (
    np.array([0.7, 0.9])
) (Note: user can add as many levels as they desire) 
Given the probability level, the respective pdf value must also be found (i.e., probability level (C% of 0.9 = pdf value of 0.004) To do this, the pdf values are sorted from highest to lowest and added up one at a time, starting from the highest pdf value (important for steps below to capture e.g. 90% not 10%). Each running total is divided by the sum of all pdf values, giving a fraction of the total probability (0 - 1). The threshold is the pdf value at which this fraction first reaches the confidence level, e.g. 0.9 for a 90% region. Every point with a pdf at or above the threshold lies inside the region.   

### 3. Filtering pins far from the line
Due to the number of points and the algorithm used to interpolate and contour a single or multiple boundaries, the program is unnecessarily computationally expensive. Therefore, Filtering was implemented to remove pins outside a range surrounding the desired threshold. 

To accomplish this, Pins with a pdf below 0.2 times the lowest threshold (pdf >= 0.2 * min(contour_levels)) lie well outside every contour line and are removed. For two regions at the 95% and 80% confidence levels (using Bimodal_data), this removes 85.28777% of the pins, so meander only triangulates about 1 in 7 of the original pins (see Figure 1). A margin below the threshold is kept, as each contour line runs between a pin above and a pin below the threshold. Further, removing pins above 1.2 times the highest threshold was also tested. This removed only an additional 4.5% of pins 89.78885% in total (See Figure 1).


![Meander filter example](figures/meanderfilter1.png)
![Meander filter example](figures/meanderfilter2.png)
*Figure 1. Effect of PDF threshold filtering on a bimodal distribution (Bimodal_data) at the 95% and 80% confidence levels, comparing the lattice with pins retained after applying the lower cutoff and both lower and upper cutoffs. Data used (bimodal_data)*

### 4. Tracing the contours
To use the Spherical_contours function of the meander algorithm, we must first transform the lat and lon to radians, accounting for the colatitude as well. From here, the remaining and newly transformed filtered points (Theta, phi and pdf) and the desired thresholds are passed to meander's spherical_contours algorithm. By doing this we build all the triangles once to spare any computational expense. By performing a linear interpolation, Meander returns one closed loop of points on the contour line (for each region and threshold). An example of this is shown in Figure 2, where a bimodal example was used with two threshold values (95% & 80%) (See a more detailed version how the meander algorithm works below)

![Bimodal contour on a plane](figures/Bimodal%20contour.png)
*Figure 2. Confidence contours for a bimodal spherical distribution. Data used (bimodal_data)*


### 5. Converting back and plotting 

For each threshold, meander returns one array per loop. Each array contains the points along that loop in order, with the last point repeating the first so the loop is closed. Each point is then converted back into latitude and longitude or inclination and declination. The points are stored by confidence level and loop, and saved with the columns probability, loop, latitude and longitude. 

**Plotting.** All plotting uses tested functions from PmagPy (Tauxe L, et al. 2016). The empty stereonet net is drawn with ipmag.plot_net. Each contour point is projected onto the net with pmag.dimap, with longitude passed as declination and latitude as inclination. As the points from meander are already in order, each loop is drawn by joining consecutive points. Points in the lower hemisphere are drawn solid and those in the upper hemisphere dashed. The plotting code was written with the assistance of Claude (Anthropic), guided by PmagPylot (Heslop, 2026).
![Visual_test_meander](figures/meanderplot.png)
*Figure 3: Plot of the linearly interpolated points from the meander algorithm on a stereonet. Data used (Bimodal_data)*

### 6. Testing against a known distribution

To test the accuracy of the code, two tests were implemented, both visual and quantitative. The visual test aimed to act as a quick verification by comparing a known contour to the one created by meander, while the quantitative test aimed to compare the number of pins or points inside a single confidence region (95%). By defining the total points (each representing an equal area) within the confidence region contoured by the meander algorithm vs. the number of an exactly known Fisher distribution


**Test 1** 
Using the same plotting functions and processes mentioned above, we were able to compare the two contours on a stereonet. To achieve a known simple contour, we gathered a range of pdf points within 1% of the earlier defined probability levels ((pdf_all >= 0.99 * probability levels eg 0.8, 0.9) & (pdf_all <= 1.01 * probability levels eg 0.8, 0.9)). The resulting pdf points and their respective lat and lon were plotted as individual points (scatter) against the contour line produced from the meander. Comparing the two, we determined that the two contours followed each other closely around its whole length, showing no visible gaps as seen in Figure 4. 

![Visual_test_meander](figures/Visual_test_meander.png)
*Figure 4: Visual test to demonstrate working code by comparing range of points and meander contours for 95% and 80% confidence levels. Data used (Bimodal_data)*


**Computational expense test**
Using Scalene, a CPU, GPU, and memory profiler for Python, we looked to determine the percentage of time and memory required to run the contour script on the Bimodal_data. These results will not only be considered as part of the final determination of which script will be used, but also to be used a method for testing further optimisation. (Note: Claude 5.5 Anthropic wrote the testing script)


![Visual_test_meander](figures/meander_comp_test.png)

Table 1: Table 1: Table showing the % of time and peak memory required to run the script.


**Computational expense test results**
The full execution of the contouring script reached a peak memory of 1606 MB, with the two main bottlenecks being the importing of the dataset and the meander algorithm. The algorithm took up 82.0% of the time required to run, with a peak memory of 639 MB. This is comparable to that of the 02_stereographic_projection and the tricontour algorithm, with a peak of 603MB. 

## How the meander algorithm works
This is a general breakdown of how the meander contour works, please refer to source code for full breakdown (https://github.com/austinschneider/meander/blob/main/meander/contour_compute.py)

Claude (anthropic 2026) was used to assist with identifying where in the source code and how these steps take place.  

### Triangulating the sphere
- The lattice points are fed into the algorithm and are converted to 3D positions on a unit sphere
- (sample_points = [(np.cos(phi)*np.sin(theta), np.sin(phi)*np.sin(theta), np.cos(theta))

- The next steps involve creating a mesh, often called a Delaunay triangulation. To achieve this, the triangulated mesh is created using SciPy's ConvexHull and hull.simplices. The resulting mesh covers the whole sphere with no gaps.
- hull = scipy.spatial.ConvexHull(sample_points)
    simplices = hull.simplices

### Finding the triangles the line passes through
The next step involves scoring each point in the mesh. To do this, the code iterates through each triangle and registers each corner point. FOr each threshold that we defined in our script, the algorithm determines which points are above/below the level. For edges of the triangles above the threshold (within the eg 95% threshold) are scored 1 and lower scored 0. For triangles where the sum of points = 0 or 3, meaning all the points are below or above the threshold pdf value are ignored as the contour will not pass through that triangle. Only when the sum = 1 or 2 does the contour slice through that triangle. 

### Joining the pieces into lines
For each triangle where a contour will pass through, an adjacent neighbouring triangle must also share a segment of said triangle.  Using a lookup dictionary, the algorithm indexes each shared segemnt. Starting at an arbitrary segment, the algorithm moves between shared segments until it reaches back at its starting point.  

### Placing the points
At this point, each contour is ordered by a bunch of triangle segments that the contour will pass through. To determine exactly where the contour should pass through on that segment, the algorithm uses a linear interpolation to determine how far along the shared segments the threshold would lie.  The algorithm gives a three-level array, containing the  different target confidence levels: contours[0], contours[1]... Importantly, the next level returns a list of the same target confidence levels but, for a bimodal example, returns multiple contours of the same confidence level eg. contours[0] [0], contours[0] [1], contours[1] [0], contours[1] [1]... The final array returns the ordered (theta, phi) points along each single loop, ready for our plotting script.


## Source and credibility 
The contouring algorithm used: meander v0.0.3 (Austin Schneider, IceCube; LGPL-3.0). It was identified that meander v0.0.3 was utilised by the IceCube Neutrino Observatory GitHub (https://github.com/icecube) for neutrino confidence regions in skyreader v1.6.3 (`plot.py`, lines 339 and 362 to 366). While no individual paper of reference has been made by reviewing the source code and use cases of the algorithm, we believe this is a credible source. 

## Limitations

- Points are placed by linear interpolation, so accuracy is limited by the pin spacing (Not really an issue with 10 million points).
- Triangulating all 10^7 pins without filtering is computationally expensive. With filtering, the step can still be slow but is an improvement.

## Final recommendation
Both the stereographic projection and the meander method traced closed contours that closely followed the pins within 1% of each threshold for Bimodal_data at the 80% and 95% confidence levels. Therefore, when the projection centre is chosen well, there is no visible difference in accuracy between the two methods. However, the stereographic method currently depends on the user's choice, whereas meander does not. For this reason, meander is recommended as the final method.

### Reasoning for using meander 

Meander works directly on the sphere, so there is no projection centre and no antipode. The stereographic method requires the user to know where the regions lie before contouring, thus making the process more involved and likly for the user to get wrong in its current state (noting additionally that coding could be done to determine the best centre). Meander places each contour point between two pins on the sphere itself, avoiding the stretching seen in the stereographic projection. Furthermore, Meander returns each contour in colatitude and longitude, which only needs converting to degrees. The stereographic method needs the pins projected, contoured, projected back and the longitude corrected, which gives more opportunities for error.

The main drawback for meander in the computational time. While it is the difference between the two methods are negligible the overall computational power required is large. Therefore, we suggest that further optimisation be investigated before a finalised and polished script is implemented following the steps detailed by Heslop and others (in prep.)

## How to run

```
%pip install numpy pandas matplotlib meander pmagpy
```

## References

- Heslop, (2026). PmagPylot. https://github.com/dave-heslop74/PmagPylot
- IceCube Collaboration (WIPAC). skyreader v1.6.3. https://github.com/icecube/skyreader
- Schneider, (2019) meander v0.0.3. https://github.com/austinschneider/meander
- Tauxe, et al.(2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17(6), 2450–2463.


