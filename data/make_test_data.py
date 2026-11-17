# make_test_data.py
#
# Makes a test data file for the contouring methods in this repository.
# The file is a Fibonacci lattice of equal-area points on a sphere. Each point
# has a probability density (pdf) value from one or more oval (Kent) regions.
#
# Output columns: latitude (degrees), longitude (degrees), pdf
# The pdf is a density per steradian, so sum(pdf) * 4 * pi / n_points = 1.
#
# This script was written with the help of Claude (Anthropic), November 2026.
# Fibonacci lattice: Gonzalez (2010), Mathematical Geosciences, 42, 49-64.
# Kent (oval) distribution: Kent (1982), Journal of the Royal Statistical Society B, 44, 71-80.
#
# HOW TO USE
# 1. Change the settings below.
# 2. Run the whole script, or paste it into one Jupyter cell and run it.
# 3. The file is saved in the same folder you run it from.

import numpy as np

# ===================== SETTINGS: change these =====================

file_name = "my_test_data.txt"
n_points = 100_000          # number of points on the sphere (100,000 gives a file of about 5 MB)

# One row per region:
#   centre lat, centre lon : where the middle of the region sits (degrees)
#   kappa                  : how tight it is (about 20 = wide, about 100 = tight)
#   beta                   : how stretched it is (0 = round, must be less than kappa / 2)
#   stretch bearing        : compass direction of the long axis (degrees from north)
#   weight                 : share of the total probability (weights are scaled to add up to 1)
regions = [
    # centre lat, centre lon, kappa, beta, stretch bearing, weight
    [80, 150, 40, 10, 30, 0.6],
    [-75, 320, 30, 8, 110, 0.4],
]

# ==================================================================


# Fibonacci lattice: equal-area points on the sphere
i = np.arange(n_points)
z = 1 - (2 * i + 1) / n_points
lat = np.degrees(np.arcsin(z))
lon = (np.degrees(2 * np.pi * i / ((1 + 5 ** 0.5) / 2))) % 360
x = np.cos(np.radians(lat)) * np.cos(np.radians(lon))
y = np.cos(np.radians(lat)) * np.sin(np.radians(lon))


def oval(centre_lat, centre_lon, kappa, beta, stretch_bearing):
    # Kent (oval) distribution on the lattice, scaled so it adds up to 1
    p, l, a = np.radians(centre_lat), np.radians(centre_lon), np.radians(stretch_bearing)
    middle = np.array([np.cos(p) * np.cos(l), np.cos(p) * np.sin(l), np.sin(p)])
    north = np.array([-np.sin(p) * np.cos(l), -np.sin(p) * np.sin(l), np.cos(p)])
    east = np.array([-np.sin(l), np.cos(l), 0.0])
    long_axis = np.cos(a) * north + np.sin(a) * east
    short_axis = np.cross(middle, long_axis)
    along = x * long_axis[0] + y * long_axis[1] + z * long_axis[2]
    across = x * short_axis[0] + y * short_axis[1] + z * short_axis[2]
    toward = x * middle[0] + y * middle[1] + z * middle[2]
    f = np.exp(kappa * (toward - 1) + beta * (along ** 2 - across ** 2))
    return f / f.sum()


# add up the regions, each scaled by its weight
total_weight = 0
for region in regions:
    total_weight = total_weight + region[5]

pdf = np.zeros(n_points)
for region in regions:
    centre_lat, centre_lon, kappa, beta, stretch_bearing, weight = region
    if beta >= kappa / 2:
        print("Warning: beta should be less than kappa / 2 for a single oval region:", region)
    pdf = pdf + (weight / total_weight) * oval(centre_lat, centre_lon, kappa, beta, stretch_bearing)

# turn it into a density per steradian
pdf = pdf * n_points / (4 * np.pi)

np.savetxt(file_name, np.column_stack([lat, lon, pdf]), delimiter=",", fmt="%.10e")
print("Saved", file_name, "with", n_points, "points and", len(regions), "regions")
