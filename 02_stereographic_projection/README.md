# 02 Stereographic projection contouring

This folder holds the second approach: the sphere is flattened onto a plane, contoured with matplotlib, and the contour lines are then wrapped back onto the sphere. It gives results that match the final method, but it depends on choosing a suitable centre point for the projection. The final method is in `03_meander`.

## Method

1. **Thresholds.** The pdf threshold for each confidence level is found from the sorted, cumulative pdf (adapted from IceCube skyreader, `handle_map_data.py`, lines 219 to 229).
2. **Removing pins far from the line.** Pins with a pdf below 0.2 times the lowest threshold are removed to reduce the run time.
3. **Unwrapping.** The remaining pins are projected onto a plane with a stereographic projection centred on a chosen point (pyproj, `Proj(proj="stere", lat_0, lon_0, R=1)`). The whole sphere fits on one plane, except the single point directly opposite the centre.
4. **Contouring.** matplotlib's `tricontour` joins the flat points into triangles and traces each contour by linear interpolation along the triangle edges.
5. **Wrapping back.** Each contour point is converted back to latitude and longitude with the inverse of the same projection (`net(x, y, inverse=True)`), with longitude from 0° to 360°.
6. **Plotting.** The lines are plotted on an equal-area net with PmagPy (Tauxe et al., 2016), as in the other folders.

## Choice of projection

Any projection can be used as long as it can be reversed exactly and does not tear the sphere through a region. Six projections were tested on a 10^5-point test file and compared with meander:

| Projection | Result |
|---|---|
| Stereographic | closed lines; same triangles as meander; biggest difference 0.002° |
| Azimuthal equidistant | closed lines; biggest difference 0.025° |
| Lambert azimuthal equal-area | closed lines; biggest difference 0.041° |
| Orthographic | half of each region missing |
| Plain latitude and longitude | lines cut open at the edge of the map, up to 25° off |
| Mercator | lines cut open at the edge of the map, up to 15° off |

The stereographic projection was chosen because it keeps circles on the sphere as circles on the plane. As the triangulation depends only on circles drawn through the points, it produces the same triangles as triangulating directly on the sphere.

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
