import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

# Load the data from the text file
drs_data_file = "Run_MS5_Timing.txt"

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

# Split file into master and slave portions
drs_master_lines = []
drs_slave_lines = []

for i in range(len(lines)):
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+8:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1006'):
        drs_slave_lines.append(lines[i+8:i+1027])  # Skips the first 8 lines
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

print(drs_master_data)
# Define voltage threshold
voltage_threshold = -70

# Initialize lists for storing crossing times
cross_time_master_list = []
cross_time_slave_list = []

#print(drs_master_data[0, : ,2])

def find_threshold_crossings(data, threshold, t_col, v_col):
    crossings = []
    for i in range(len(data)):
        # Extract voltage and time columns
        voltage = data[i, :, v_col]  # Assuming voltage is in the 3rd column
        time = data[i, :, t_col]     # Assuming time is in the 2nd column

        # Check for threshold crossings
        below_threshold = voltage <= threshold
   
        if np.any(below_threshold):
            # Find indices where crossing occurs
            cross_indices = np.where(np.diff(below_threshold.astype(int)))[0] + 1  # Find crossing indices
            
            index = cross_indices[0]
            # Use linear interpolation to find exact crossing time
            if index > 0 and index < len(voltage) - 1:  # Ensure valid index
                t1, t2 = time[index - 1], time[index]
                v1, v2 = voltage[index - 1], voltage[index]

                # Linear interpolation to find crossing time
                crossing_time = t1 + (threshold - v1) * (t2 - t1) / (v2 - v1)
                if v2 < v1: #For only downward crossing (first trigger)
                    crossings.append(crossing_time)

    return crossings

# Find crossings for master and slave data
cross_time_master_list = find_threshold_crossings(drs_master_data, voltage_threshold, 1, 2)
print(np.mean(cross_time_master_list))
#print(cross_time_master_list)
cross_time_slave_list = find_threshold_crossings(drs_slave_data, voltage_threshold, 1, 2)
print(np.mean(cross_time_slave_list))
#print(cross_time_slave_list)

# Output the results
print(f'Master threshold crossings count: {len(cross_time_master_list)}')
print(f'Slave threshold crossings count: {len(cross_time_slave_list)}')

# Now you can calculate time differences between master and slave crossings
time_diff_hist = []
min_length = min(len(cross_time_master_list), len(cross_time_slave_list))

for i in range(min_length):
    time_diff = cross_time_master_list[i] - cross_time_slave_list[i]
    time_diff_hist.append(time_diff)

time_diff_hist = np.array(time_diff_hist)

# Statistics and histogram
time_diff_mean = np.mean(time_diff_hist)
time_diff_rms = "{:.2f}".format(np.sqrt(np.var(time_diff_hist, ddof=0)))

print(f'Mean time difference: {time_diff_mean}')
print(f'RMS of time difference: {time_diff_rms}')

# Plotting the time differences
plt.hist(time_diff_hist, bins=50)
#plt.axvline(x=-6, color='red', linestyle='--', label='x=-6')
#plt.axvline(x=6, color='red', linestyle='--', label='x=6')
plt.autoscale(enable=True, axis='x')
plt.margins(x=0.25)
plt.title(f'Timing difference across M and S5 \n mean: {time_diff_mean} \n rms: {time_diff_rms}')
plt.xlabel('min_master - min_slave (ns)')
plt.ylabel("frequency")
plt.legend()
plt.show()
