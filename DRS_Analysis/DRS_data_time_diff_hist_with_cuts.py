import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

drs_data_file = "Run97_NewSquarePulse_12Masterdelay_MCh1SCh1_5GHz.txt"

with open(drs_data_file, 'r') as f: #Readsfile
    lines = f.readlines()
        
    #Returns all lines from data file into a list

#Check:
#print(lines) 

drs_master_lines = []
drs_slave_lines = []

for i in range(len(lines)): #Split file into master and slave portions
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+8:i+1027]) #Skips the first 5 lines
        #drs_master_lines.append(lines[i+3:i+1027])
        # i += 1027
        continue
    
    if lines[i].startswith('Packet  1002'):
        drs_slave_lines.append(lines[i+8:i+1027]) #Skips the first 5 lines
        # i += 1027
        continue

#Check:
#print(f'dml: {drs_master_lines[1]}') 
#print(drs_slave_lines)

drs_master_data = []
drs_slave_data = []

for d in drs_master_lines: #Turns each line from the file into a usable list
    temp = []
    for l in d:
        s = l.split('|') 
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']

        temp.append(s)

    drs_master_data.append(temp)

drs_master_data = np.array(drs_master_data)

for d in drs_slave_lines:
    temp = []
    for l in d:
        s = l.split('|')
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']
    
        temp.append(s)

    drs_slave_data.append(temp)

drs_slave_data = np.array(drs_slave_data)

voltage_threshold = 100

"""min_time_master_list = []
min_time_slave_list = []
for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2]) #Finds index of voltage min in 3rd column
    if abs(drs_master_data[i, min_index, 2]) >= voltage_threshold: #Checks if value meets voltage threshold
        min_time_master = drs_master_data[i, min_index, 1] #Selects the associated time from the 2nd column
        min_time_master_list.append(min_time_master)

    min_index_slave = np.argmin(drs_slave_data[i, :, 2])
    if abs(drs_slave_data[i, min_index_slave, 2]) >= voltage_threshold:
        min_time_slave = drs_slave_data[i, min_index_slave, 1]
        min_time_slave_list.append(min_time_slave)""" 

min_time_master_list = []
min_time_slave_list = []
for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2]) #Finds index of voltage min in 3rd column
    min_index_slave = np.argmin(drs_slave_data[i, :, 2])

    if abs(drs_master_data[i, min_index, 2]) >= voltage_threshold and abs(drs_slave_data[i, min_index_slave, 2]) >= voltage_threshold: #Checks if value meets voltage threshold
        min_time_master = drs_master_data[i, min_index, 1] #Selects the associated time from the 2nd column
        min_time_master_list.append(min_time_master)

        min_time_slave = drs_slave_data[i, min_index, 1]
        min_time_slave_list.append(min_time_slave)

#Note: There are some negative time values in the data. How can I deal with these?

print(len(min_time_master_list))
print(len(min_time_slave_list))

#Creating time_diff_data. Organized this way to deal with indexing issues due to cuts
time_diff_hist = []
if len(min_time_master_list) < len(min_time_slave_list):
    for i in range(len(min_time_master_list)):
        time_diff = min_time_master_list[i] - min_time_slave_list[i]
        time_diff_hist.append(time_diff)

else:
    for i in range(len(min_time_slave_list)):
        time_diff = min_time_master_list[i] - min_time_slave_list[i]
        time_diff_hist.append(time_diff)

time_diff_hist = np.array(time_diff_hist)
print(f'Time_diff_hist length: {len(time_diff_hist)}')

#Stats after voltage cut
time_diff_mean = np.mean(time_diff_hist)
print(f'mean: {time_diff_mean}')
time_diff_rms = np.sqrt(np.var(time_diff_hist, ddof=1) )
print(f'rms: {time_diff_rms}')

#Filtering time_diff_hist by percentile cut to deal with large outliers
"""lower_percentile = 5
upper_percentile = 95

lower_bound = np.percentile(time_diff_hist, lower_percentile)
upper_bound = np.percentile(time_diff_hist, upper_percentile)"""

#Filtering by sd cut. May not be appropriate.
"""lower_bound = time_diff_mean - (5 * time_diff_rms)
upper_bound = time_diff_mean + (5 * time_diff_rms)

filtered_time_diff_hist = time_diff_hist[(time_diff_hist >= lower_bound) & (time_diff_hist <= upper_bound)]"""

filtered_time_diff_hist = time_diff_hist

#Stats after voltage + bound cuts
filtered_time_diff_mean = np.mean(filtered_time_diff_hist)
print(f'f_mean: {filtered_time_diff_mean}')
filtered_time_diff_hist_rms = "{:.2f}".format(np.sqrt(np.var(filtered_time_diff_hist, ddof=1) ))
print(f'f_rms: {filtered_time_diff_hist_rms}')

#Shifting to 0
"""filtered_time_diff_hist = filtered_time_diff_hist - filtered_time_diff_mean"""
print(f'filtered_time_diff_hist length: {len(filtered_time_diff_hist)}')

#Time Difference Histogram
plt.hist(filtered_time_diff_hist, bins = 50)
#plt.yscale("log")
plt.axvline(x=6, color='red', linestyle = '--', label = 'x=6')
plt.axvline(x=-6, color='red', linestyle = '--', label = 'x=-6')
plt.xlim(-5,5)
plt.title(f'Timing difference across two boards \n rms: {filtered_time_diff_hist_rms}')
plt.xlabel('min_master - min_slave (ns)')
plt.ylabel("frequency")
plt.show()
