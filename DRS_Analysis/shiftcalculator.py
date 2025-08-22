import numpy as np

data1 = [1,2,3,4,5]
data2 = [3,4,5,6,7]

def calculate_mse(data1, data2, shift):
    # Shift data2 and compute MSE
    shifted_data2 = np.roll(data2, shift)
    mse = np.mean((data1 - shifted_data2) ** 2)
    return mse

shifts = np.arange(-len(data2) + 1, len(data1))
mse_values = [calculate_mse(data1, data2, shift) for shift in shifts]
print(mse_values)

# Find the shift that gives the minimum MSE
best_shift = shifts[np.argmin(mse_values)]
print(f'Best shift: {best_shift}')

"""import numpy as np
from scipy.signal import correlate

# Sample data
data1 = np.array([1,2,3,4,5])  # Your first dataset
data2 = np.array([1,2,3,4,5])  # Your second dataset (shifted)

# Compute cross-correlation
correlation = correlate(data1, data2, mode='valid', method='auto')
print(correlation)
lag = np.arange(-len(data1) + 1, len(data2))

# Find the lag corresponding to the maximum correlation
max_lag = lag[np.argmax(correlation)]
print(f'Maximum shift: {max_lag}')"""

"""import numpy as np
from dtaidistance import dtw

# Sample data
data1 = np.array([1,2,3,4,5 ,6, 7, 8 ,9 ,10, 0])  # Your first dataset
data2 = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  # Your second dataset (shifted)

# Compute DTW distance
distance = dtw.distance(data1, data2)
print(f'DTW distance: {distance}')"""

"""import numpy
a = numpy.array([0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0, 0, 0, 0, 0])
b = numpy.array([0, 0, 0, 0, 0, 1, 2, 3, 4, 3, 2, 1, 0, 1, 2, 3, 4, 3, 2, 1, 0])

print(numpy.mean(a))
print(numpy.mean(b))"""