# Data

This folder holds the example data sets used by every method in this repository.

| File | What it is |
|---|---|
| `Unimodal_data.txt.gz` | a distribution with a single region (one peak) |
| `Bimodal_data.txt.gz` | a distribution with two separate regions, such as normal and reversed poles |

## Format

Each row is one point of an equal-area Fibonacci lattice (González, 2010). There are three comma-separated columns and no header row:

| Column | Meaning |
|---|---|
| 1 | latitude (°) |
| 2 | longitude (°), 0° to 360° |
| 3 | pdf (per steradian) |

In pole space, latitude and longitude are the pole position. In directional space, latitude is the inclination and longitude is the declination.

## Loading the data

From a notebook inside any method folder:

```python
lat, lon, pdf = np.loadtxt("../data/Unimodal_data.txt.gz", delimiter=",", unpack=True)
```

`np.loadtxt` reads the compressed `.gz` file directly, so it does not need to be unzipped first. The path `../data/` means "go up one folder, then into `data`", which works once the whole repository has been downloaded.

## File size

GitHub's website only accepts files up to 25 MB, and rejects any file over 100 MB. The full 10^7-point data sets are therefore too large to store here. The files in this folder are compressed copies with fewer points (a 10^6-point file is about 15 MB once compressed). A compressed copy can be written with:

```python
np.savetxt("Unimodal_data.txt.gz", np.column_stack([lat, lon, pdf]), delimiter=",", fmt="%.6f,%.6f,%.6e")
```

## Reference

González, Á. (2010). Measurement of areas on a sphere using Fibonacci and latitude–longitude lattices. *Mathematical Geosciences*, 42, 49–64.
