import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

# Load the data from the text file
drs_data_file = "Run97_NewSquarePulse_12Masterdelay_MCh1SCh1_5GHz.txt"

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

# Split file into master and slave portions
drs_master_lines = []
drs_slave_lines = []

for i in range(len(lines)):
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1002'):
        drs_slave_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

# Convert lines into usable arrays
def parse_data(lines):
    data = []
    for d in lines:
        temp = []
        for l in d:
            s = l.split('|')
            s = [s[0].strip()] + s[1].split(' ')
            s = [float(w) for w in s if w != '' and w != '\n']
            temp.append(s)
        data.append(temp)
    return np.array(data)

drs_master_data = parse_data(drs_master_lines)
drs_slave_data = parse_data(drs_slave_lines)

# Define voltage threshold
voltage_threshold = -200

# Initialize lists for storing crossing times
cross_time_master_list = []
cross_time_slave_list = []

#print(drs_master_data[0, : ,2])

master_crossings = []
#for i in range(len(drs_master_data)):

# Extract voltage and time columns
voltage = drs_master_data[0, :, 2]  # Assuming voltage is in the 3rd column
time = drs_master_data[0, :, 1]     # Assuming time is in the 2nd column

# Check for threshold crossings
below_threshold = voltage <= voltage_threshold
print(f'below_threshold: {below_threshold}')
if np.any(below_threshold):
    # Find indices where crossing occurs
    print(np.diff(below_threshold.astype(int)))
    print(np.where(np.diff(below_threshold.astype(int))))
    print(np.where(np.diff(below_threshold.astype(int)))[0])
    print(np.where(np.diff(below_threshold.astype(int)))[0]+1)
    cross_indices = np.where(np.diff(below_threshold.astype(int)))[0] + 1  # Find crossing indices. 
    print(f'crossing indices: {cross_indices}')

    index = cross_indices[0]
    # Use linear interpolation to find exact crossing time
    if index > 0 and index < len(voltage) - 1:  # Ensure valid index
        t1, t2 = time[index - 1], time[index]
        v1, v2 = voltage[index - 1], voltage[index]

        # Linear interpolation to find crossing time
        crossing_time = t1 + (voltage_threshold - v1) * (t2 - t1) / (v2 - v1)

        if v2 < v1: #For only downward crossing (first trigger)
            master_crossings.append(crossing_time)

print(master_crossings)