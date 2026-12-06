# 01 Polar angle sorting

This folder holds the first approach used to trace confidence-region contours. It is kept to show how the final method developed, and is not recommended for use. The final method is in `03_meander`.

## Method

1. The pdf threshold for each confidence level is found from the sorted, cumulative pdf (adapted from IceCube skyreader, `handle_map_data.py`, lines 219 to 229).
2. The edge pins are selected: every pin with a pdf within 1% of the threshold.
3. The pin with the highest pdf is found. This acts as the centre point.
4. The compass bearing from the centre point to every edge pin is calculated with the initial great-circle bearing formula (Veness, Movable Type Scripts).
5. The edge pins are sorted by bearing and joined in that order, with the first pin repeated at the end to close the loop.

This ordering step is a polar angle sort, the same idea used in the Graham scan (Graham, 1972).

## Notebooks

| Notebook | What it does |
|---|---|
| `polar_angle_sorting_01.ipynb` | one region |
| `polar_angle_sorting_02_split.ipynb` | two regions: the lattice is split at the equator and each hemisphere gets its own centre point |

## Results

When tested against a Fisher distribution with an exactly known contour, the line lay on average about 0.37° inside the true boundary with 10^5 points, or about half the spacing between points. As the edge pins all lie inside the threshold, the line always falls inside the true boundary, so the region is drawn slightly too small.

## Limitations

- The line runs through the pins themselves, with no interpolation between them, so its accuracy is limited by the spacing of the lattice.
- It only works for regions where every bearing from the centre crosses the boundary once. Curved regions are joined incorrectly.
- The split version assumes each region lies within one hemisphere. A region that crosses the equator is cut in two.
- The result depends on the width of the band of edge pins (1%).

These problems led to placing the boundary between pins by interpolation, and to joining the line by shared triangle edges rather than by bearing, as used in `03_meander`.

## Figures

Figures produced by the notebooks are in `figures/`.

## References

- Graham, R. L. (1972). An efficient algorithm for determining the convex hull of a finite planar set. *Information Processing Letters*, 1(4), 132–133.
- Veness, C. Calculate distance, bearing and more between latitude/longitude points. Movable Type Scripts. https://www.movable-type.co.uk/scripts/latlong.html
