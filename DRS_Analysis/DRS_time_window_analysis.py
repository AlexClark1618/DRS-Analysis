import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

# Load the data from the text file
drs_data_file = "Run_MS1_Timing.txt"

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

# Split file into master and slave portions
drs_master_lines = []
drs_slave1_lines = []
drs_slave2_lines = []
drs_slave3_lines = []
drs_slave4_lines = []
drs_slave5_lines = []


for i in range(len(lines)):
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1002'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1003'):
        drs_slave2_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1004'):
        drs_slave3_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1005'):
        drs_slave4_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue
    if lines[i].startswith('Packet  1006'):
        drs_slave5_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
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
drs_slave1_data = parse_data(drs_slave1_lines)
drs_slave2_data = parse_data(drs_slave2_lines)
drs_slave3_data = parse_data(drs_slave3_lines)
drs_slave4_data = parse_data(drs_slave4_lines)
drs_slave5_data = parse_data(drs_slave5_lines)

def time_window_length(data):

    time_diff_list = []

    for i in range(len(data)):
        temp_event_time_data = data[i][:,1]

        time_diff_list.append(temp_event_time_data[-1]-temp_event_time_data[0])

    return time_diff_list

master_time_length_window = time_window_length(drs_master_data)
slave1_time_length_window = time_window_length(drs_slave1_data)
slave2_time_length_window = time_window_length(drs_slave2_data)
slave3_time_length_window = time_window_length(drs_slave3_data)
slave4_time_length_window = time_window_length(drs_slave4_data)
slave5_time_length_window = time_window_length(drs_slave5_data)


#print(max(time_window_length(drs_slave_data)))
#print(min(time_window_length(drs_slave_data)))

def bin_size(data):

    bin_size_list = []

    for i in range(len(data)):
        temp_event_time_data = data[i][:,1]

        for j in range(len(temp_event_time_data)-1):
            bin_size_list.append(temp_event_time_data[j+1]-temp_event_time_data[j])

    return bin_size_list

master_bin_size = bin_size(drs_master_data)
slave1_bin_size = bin_size(drs_slave1_data)
slave2_bin_size = bin_size(drs_slave2_data)
slave3_bin_size = bin_size(drs_slave3_data)
slave4_bin_size = bin_size(drs_slave4_data)
slave5_bin_size = bin_size(drs_slave5_data)


#print(min(bin_size(drs_master_data)))

plt.hist(master_time_length_window, alpha=0.5, label = 'M' , bins=50)
plt.hist(slave1_time_length_window, alpha=0.5,  label = 'S1' ,bins=50)
plt.hist(slave2_time_length_window, alpha=0.5,label = 'S2' , bins=50)
plt.hist(slave3_time_length_window, alpha=0.5,label = 'S3' , bins=50)
plt.hist(slave4_time_length_window, alpha=0.5,label = 'S4' , bins=50)
plt.hist(slave5_time_length_window, alpha=0.5,label = 'S5' , bins=50)

#plt.axvline(x=-6, color='red', linestyle='--', label='x=-6')
#plt.axvline(x=6, color='red', linestyle='--', label='x=6')
plt.autoscale(enable=True, axis='x')
plt.margins(x=0.1)
plt.title(f'Time Window Histogram (All Boards)')
plt.xlabel('Time Window Length (ns)')
plt.ylabel("frequency")
plt.legend()
plt.show()


all_time_window_data = [master_time_length_window, slave1_time_length_window, slave2_time_length_window, slave3_time_length_window, slave4_time_length_window, slave5_time_length_window]
fig, axes = plt.subplots(2,3, figsize=(16, 3))
axes = axes.flatten() #To make sure axes arent an array

# Use enumerate on grouped data
for i, (data, ax) in enumerate(zip(all_time_window_data, axes)):
    ax.hist(data, bins=50, edgecolor='black')
    ax.set_title(f'DRS Board {i+1} Time Window Length \n rms: {np.std(data)}')

plt.tight_layout()
plt.show()

all_bin_data = [master_bin_size, slave1_bin_size, slave2_bin_size, slave3_bin_size, slave4_bin_size, slave5_bin_size]
fig, axes = plt.subplots(2,3, figsize=(16, 3))
axes = axes.flatten() #To make sure axes arent an array
# Use enumerate on grouped data
for i, (data, ax) in enumerate(zip(all_bin_data, axes)):
    ax.hist(data, bins=50, edgecolor='black')
    ax.set_title(f'DRS Board {i+1} Bin Size \n rms: {np.std(data)}')

plt.tight_layout()
plt.show()
