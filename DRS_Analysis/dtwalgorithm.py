from dtaidistance import dtw
import numpy as np

# Sample time series data
series1 = np.array([1, 2, 3, 4, 5])
series2 = np.array([1,2,3, 4, 5])  # Shifted by 1

# Compute DTW distance and warping path
path = dtw.warping_path(series1, series2)

#print(f'DTW distance: {distance}')
print(f'Warping path: {path}')

# Analyzing the warping path for shift information
shift_amount = path[-1][1] - path[0][1]  # Change in indices in the second series
print(f'Approximate shift: {shift_amount}')