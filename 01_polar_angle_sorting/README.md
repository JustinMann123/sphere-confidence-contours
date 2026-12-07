# 01 Polar angle sorting

This folder holds the first approach used to trace confidence-region contours. It is kept to show how the final method developed, and is not recommended for use. The final method is in 03_meander.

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

- The line runs through the pins themselves, with no interpolation between them, so its accuracy is limited by the spacing of the lattice.
- Can only contour one confidence region. (Note: it is possible to contour multiple, but not with the current script)
- It only works for regions where every bearing from the centre crosses the boundary once i.e a crescent shape. Curved regions can be joined incorrectly or points missed.
- The split version assumes each region lies within one hemisphere. A region that crosses the equator is cut in two.
- The result depends on the width of the band of edge pins (1%).


