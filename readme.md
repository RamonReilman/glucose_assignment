# Glucose analysis
This repo contains a short data analysis of given glucose data.

Author:
Ramon Reilman, hanze hogeschool, bvf3.

## Analysis information
The analysis starts with quality controll of the data, removing duplicates, looking and extracting glucose trends over time. Smoothing noisy data.
A smoothing class has been created and can be found in `smoothing.py`. This file contains a class that can be used to smooth data using 4 different algorithms.

1. moving_average
2. lowess
3. Savitzky Golay
4. fourier

One interesting area of the data has been smoothed using these algorithms.

The logbooks ends with a conclusion on interesing things found, notes, and possible riscs.

## Libraries used

- Pandas
- Seaborn
- matplotlib
- scipy
- numpy
- statsmodels