# Sphere Confidence Contours

Python code for drawing confidence region contours (for example, the 95% region) of a probability distribution on a sphere, with a focus on palaeomagnetic directions and poles.



## Background

* Each file contains a designated README with all the relevant information, such as the methods used, testing, results, limitations, and a final recommendation. Additionally, each of the methods contains the final .ipynb as well as the .ipynb script used to determine the computational expense. 

## Methods in this repository

Each method has its own folder with a notebook, a short README and figures. The folders are numbered in the order the methods were developed.

| Folder | Method | Separate regions? | Works anywhere on the sphere? | Status |
|---|---|---|---|---|
| [01_polar_angle_sorting](01_polar_angle_sorting) | Polar angle sorting | No | No | Dropped |
| [02_stereographic_projection](02_stereographic_projection) | Stereographic projection + Matplotlib tricontour | Yes | Yes, except near the point opposite the centre | Alternative |
| [03_meander](03_meander) | Meandering triangles (meander) | Yes | Yes | Recommended |

```
sphere-confidence-contours/
├── README.md
├── data/
├── 01_polar_angle_sorting/
├── 02_stereographic_projection/
└── 03_meander/
```


## What you need

Python 3 with numpy, matplotlib and meander. PmagPy is also needed for the stereonet plots.  Anything missing can be installed by running this line:

```
%pip install numpy matplotlib meander pmagpy pyproj 
```


## References
- Anthropic. (2026). *Claude* [Large language model]. https://claude.ai
- Heslop, D. (2026). *PmagPylot* [Knowledge base]. GitHub. https://github.com/dave-heslop74/PmagPylot
- Schneider, A. (2019). *meander* (Version 0.0.3) [Computer software]. https://github.com/austinschneider/meander
- Tauxe, L., Shaar, R., Jonestrask, L., Swanson-Hysell, N. L., Minnett, R., Koppers, A. A. P., Constable, C. G., Jarboe, N., Gaastra, K., & Fairchild, L. (2016). PmagPy: Software package for paleomagnetic data analysis and a bridge to the Magnetics Information Consortium (MagIC) Database. *Geochemistry, Geophysics, Geosystems*, 17. https://doi.org/10.1002/2016GC006307
- WIPAC Developers. (2026). *skyreader* (Version 1.6.3) [Computer software]. IceCube Neutrino Observatory. https://github.com/icecube/skyreader

## Author

Justin Mann, The Australian National University.
Supervisor: Dr David Heslop, Research School of Earth Sciences, The Australian National University

## Acknowledgements
## Use of generative AI

Claude, a large language model developed by Anthropic (Anthropic, 2026), was used throughout this project to assist with code, test data and documentation. All code was run, tested and checked by the author, and the author is responsible for all methods and results presented.

- **Test data:** Claude generated the synthetic test datasets and wrote `Bimodal_data`, which builds a Fibonacci lattice and scores it with two separate confidence regions 

- **01 Polar angle sorting** - assisted in the generation of code that i was not able to figure out 
- **02 02_stereographic_projection** - assisted in the generation of code that i was not able to figure out 
- **03 meander:** Claude was used to explain the IceCube project and its source code, as well as point out the code implmented by them to use with meander so i could copy and implemted it on my project . It was also used to adapt parts of the code that I could not figure out. 
  
- **Plotting:** Claude was used in conjunction with Heslop, D. (2026). *PmagPylot to determine the most suitable plotting to integrate with PYMAGpy. 

## Licence

This project is licensed under the BSD 3-Clause License. See [LICENSE](LICENSE) for details.
