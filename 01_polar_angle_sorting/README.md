# 01 Polar angle sorting

This folder holds the first approach used to trace confidence-region contours. It has two separate scripts. It is kept to show how the final method was developed and is not recommended for use. The final method is in 03_meander.

## Method

1. The pdf threshold for each confidence level is found from the sorted.
2. The edge pins are selected: every pin with a pdf within 1% of the threshold.
3. The pin with the highest pdf is found. This acts as the centre point.
4. The compass bearing from the centre point to every edge pin is calculated with the initial great-circle bearing formula.
5. The edge pins are sorted by bearing and joined in that order, with the first pin repeated at the end to close the loop.



## Notebooks

| Notebook | What it does |
|---|---|
| polar_angle_sorting_01.ipynb | one region |
| polar_angle_sorting_02_split.ipynb | two regions: the lattice is split at the equator and each hemisphere gets its own centre point |

## Results
No testing was conducted

## Limitations

-The contour is drawn by joining pins that lie close to the threshold, with no interpolation between pins. Therefore, the accuracy is limited by the range set and the spacing between the pins.
-Pins are selected within a band around the threshold. If the band is too narrow, parts of the line have no pins and gaps appear. A wide band will cause zig-zagging of the contour. 
- Sorting by bearing from the peak assumes the line is crossed only once in every direction from the centre. Long, curved (e.g., crescent-shaped) or irregular regions break this assumption, and parts of the region will be cut off. 
-The method has no way of telling which pins belong to which region.
-  A distribution with two regions can not be drawn as only one peak pdf value os determind, so it cannot be represented by one sorted line.



