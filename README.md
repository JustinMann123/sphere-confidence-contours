# Sphere Confidence Contours

Python code for drawing confidence region contours (for example the 95% region) of a probability distribution on a sphere, with a focus on palaeomagnetic directions and poles.

![Example contours](04_meander/figures/example_contours.png)

## Background

*To do: write 3 to 4 sentences here. Suggested points: what a confidence region is; why palaeomagnetic distributions are on a sphere (directions and poles); why simple methods struggle on a sphere (the 0/360 line, the poles, and distributions with two separate regions).*

## Methods in this repository

Each method has its own folder with a notebook, a short README and figures. The folders are numbered in the order the methods were developed.

| Folder | Method | Handles two regions? | Works anywhere on the sphere? | Notes |
|---|---|---|---|---|
| [01_ship_and_bearing](01_ship_and_bearing) | Ship and bearing | *to fill* | *to fill* | *to fill* |
| [02_ship_and_bearing_split](02_ship_and_bearing_split) | Ship and bearing, split into two halves | *to fill* | *to fill* | *to fill* |
| [03_marching_triangles](03_marching_triangles) | Marching triangles | *to fill* | *to fill* | *to fill* |
| [04_meander](04_meander) | meander (final method) | *to fill* | *to fill* | *to fill* |

## Repository layout

```
sphere-confidence-contours/
├── README.md                     overview (this file)
├── requirements.txt              Python packages needed
├── data/                         test data shared by every method
│   ├── make_test_data.py         script that makes the test data
│   ├── bimodal_A.txt
│   └── bimodal_B.txt
├── 01_ship_and_bearing/
├── 02_ship_and_bearing_split/
├── 03_marching_triangles/
└── 04_meander/
```

## Installation

Install the required packages from the top folder of this repository:

```
pip install -r requirements.txt
```

## How to run

1. Open the folder of the method you want to look at.
2. Open its notebook in Jupyter.
3. Select **Kernel > Restart & Run All**.

Each notebook loads its data from the shared `data` folder.

## Test data

The `data` folder contains two test files made by `data/make_test_data.py`. Each file is a Fibonacci lattice of 100,000 equal-area points on a sphere, with three columns: latitude (degrees), longitude (degrees) and probability density (pdf). The pdf values come from a mix of two oval (Kent) distributions.

- `bimodal_A.txt`: one region near each pole, similar to normal and reversed polarity data.
- `bimodal_B.txt`: two regions in the same part of the sphere, both crossing the 0/360 longitude line.

Running `python data/make_test_data.py` makes the same two files again.

## Limitations

*To do: list the main limitations, for example how the point spacing limits accuracy, and any assumptions about the input data.*

## References

- González, Á. (2010). Measurement of areas on a sphere using Fibonacci and latitude–longitude lattices. *Mathematical Geosciences*, 42, 49–64. https://doi.org/10.1007/s11004-009-9257-x
- Schneider, A. (2019). *meander* (Version 0.0.3) [Computer software]. https://github.com/austinschneider/meander
- Tauxe, L., Shaar, R., Jonestrask, L., Swanson-Hysell, N. L., Minnett, R., Koppers, A. A. P., Constable, C. G., Jarboe, N., Gaastra, K., & Fairchild, L. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17. https://doi.org/10.1002/2016GC006307
- WIPAC Developers. (2026). *skyreader* (Version 1.6.3) [Computer software]. IceCube Neutrino Observatory. https://github.com/icecube/skyreader

## Author

Justin Mann, The Australian National University.
Supervisor: A/Prof David Heslop.

## Acknowledgements

*To do: add an AI-use statement here if your course requires one.*

## Licence

*To do: add a licence once confirmed with your supervisor.*
