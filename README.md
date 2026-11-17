# Sphere Confidence Contours

Python code for drawing confidence region contours (for example, the 95% region) of a probability distribution on a sphere, with a focus on palaeomagnetic directions and poles.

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
├── data/                         test data shared by every method
│   ├── make_test_data.py         script for making your own test data
│   ├── bimodal_A.txt
│   └── bimodal_B.txt
├── 01_ship_and_bearing/
├── 02_ship_and_bearing_split/
├── 03_marching_triangles/
└── 04_meander/
```

## What you need

Python 3 with numpy, matplotlib and meander. PmagPy is also needed for the stereonet plots. Anaconda already includes numpy and matplotlib. Anything missing can be installed by running this in a Jupyter cell:

```
%pip install numpy matplotlib meander pmagpy
```

## How to use

1. Download the repository by clicking the green **Code** button and then **Download ZIP**, or copy the code straight from any notebook.
2. Open the folder of the method you want to look at.
3. Open its notebook in Jupyter and select **Kernel > Restart & Run All**.

Each notebook loads its data from the shared `data` folder.

## Test data

The `data` folder contains two example files. Each is a Fibonacci lattice of 100,000 equal-area points on a sphere, with three columns: latitude (degrees), longitude (degrees) and probability density (pdf). The pdf values come from a mix of two oval (Kent) distributions.

| File | Description | Settings used (centre lat, centre lon, kappa, beta, stretch bearing, weight) |
|---|---|---|
| `bimodal_A.txt` | one region near each pole, similar to normal and reversed polarity data | `[84.2, 35.9, 29.3, 5.9, 23.1, 0.56]` and `[-75.0, 189.3, 23.2, 7.0, 56.2, 0.44]` |
| `bimodal_B.txt` | two regions in the same part of the sphere, both crossing the 0/360 longitude line | `[-13.9, 18.6, 35.0, 7.0, 15.9, 0.66]` and `[24.5, 347.2, 88.5, 17.7, 159.8, 0.34]` |

To download a single file, click on it and then click the **Download raw file** button.

### Making your own test data

`data/make_test_data.py` makes a new test file with your own settings: the number of points, and the position, size, shape and weight of each region. Change the settings at the top of the script and run it, or paste it into a Jupyter cell. Entering the settings in the table above recreates the two example files exactly.

## Limitations

*To do: list the main limitations, for example how the point spacing limits accuracy, and any assumptions about the input data.*

## References
- Anthropic. (2026). *Claude* [Large language model]. https://claude.ai
- González, Á. (2010). Measurement of areas on a sphere using Fibonacci and latitude–longitude lattices. *Mathematical Geosciences*, 42, 49–64. https://doi.org/10.1007/s11004-009-9257-x
- Heslop, D. (2026). *PmagPylot* [Knowledge base]. GitHub. https://github.com/dave-heslop74/PmagPylot (commit e0415cd, accessed 17 November 2026)
- Kent, J. T. (1982). The Fisher-Bingham distribution on the sphere. *Journal of the Royal Statistical Society: Series B*, 44(1), 71–80.
- Schneider, A. (2019). *meander* (Version 0.0.3) [Computer software]. https://github.com/austinschneider/meander
- Tauxe, L., Shaar, R., Jonestrask, L., Swanson-Hysell, N. L., Minnett, R., Koppers, A. A. P., Constable, C. G., Jarboe, N., Gaastra, K., & Fairchild, L. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17. https://doi.org/10.1002/2016GC006307
- WIPAC Developers. (2026). *skyreader* (Version 1.6.3) [Computer software]. IceCube Neutrino Observatory. https://github.com/icecube/skyreader

## Author

Justin Mann, The Australian National University.
Supervisor: A/Prof David Heslop.

## Acknowledgements
## Use of generative AI

Claude, a large language model developed by Anthropic (Anthropic, 2026), was used throughout this project to assist with code, test data and documentation. All code was run, tested and checked by the author, and the author is responsible for all methods and results presented.

- **Test data:** Claude generated the synthetic test datasets and wrote `data/#######.py`, which builds a Fibonacci lattice and scores it with one or more Kent distributions.
- **01 Ship and bearing - 02 Ship and bearing, split:** The method was designed by the author. Claude explained each step, provided hints and the bearing formula, and helped to find and fix errors.
- **02 
- **04 meander:** Claude explained its source code and provided parts of code for the contouring steps. Further, Assitance with understanding the IceCube skyreader code that the cutoff calculation is adapted from.
- **Plotting:** Claude provided code for fixing the 0/360 longitude jump on latitude and longitude plots, and for plotting contours on an equal-area stereonet using PmagPy.



## Licence

This project is licensed under the BSD 3-Clause License. See [LICENSE](LICENSE) for details.
