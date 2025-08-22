import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

drs_data_file = "Run211_test_100_delay_both_MCh1MCh2.txt"

with open(drs_data_file, 'r') as f: #Readsfile
    lines = f.readlines()
    #Returns all lines from data file into a list

#Check:
#print(lines) 

drs_master_lines = []
drs_slave_lines = []

for i in range(len(lines)): #Split file into master and slave portions
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+3:i+1027])
        # i += 1027
        continue
    
    if lines[i].startswith('Packet  1002'):
        drs_slave_lines.append(lines[i+3:i+1027])
        # i += 1027
        continue

#Check:
#print(drs_master_lines) 
#print(drs_slave_lines)

drs_master_data = []
drs_slave_data = []

for d in drs_master_lines: #Turns each line from the file into a usable list
    temp = []
    for l in d:
        s = l.split('|').strip()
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

min_time_master_list = []
min_time_slave_list = []
for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2]) #Finds index of voltage min in 3rd column
    min_time_master = drs_master_data[i, min_index, 1] #Selects the associated time from the 2nd column
    min_time_master_list.append(min_time_master)

    min_index_slave = np.argmin(drs_slave_data[i, :, 2])
    min_time_slave = drs_slave_data[i, min_index_slave, 1]
    min_time_slave_list.append(min_time_slave)

time_diff_hist = []
for i in range(len(min_time_master_list)):
    time_diff = min_time_master_list[i] - min_time_slave_list[i]
    time_diff_hist.append(time_diff)

time_diff_hist = np.array(time_diff_hist)

#Time Diff Mean
time_diff_mean = np.mean(time_diff_hist)
print(time_diff_mean)

#Time Diff Std
"""time_diff_std = np.std(time_diff_hist)
print(time_diff_std)"""

#RMS
time_diff_rms = "{:.2f}".format(np.sqrt(np.var(time_diff_hist, ddof=1) ))
print(f'rms: {time_diff_rms}')

#Dealing with time offset
"""time_diff_hist = time_diff_hist - time_diff_mean"""

#Time Difference Histogram
plt.hist(time_diff_hist, bins = 300)
#plt.yscale('log')
plt.axvline(x=6, color='red', linestyle = '--', label = 'x=6')
plt.axvline(x=-6, color='red', linestyle = '--', label = 'x=-6')
plt.xlim(-40,40)
plt.title(f'Timing difference across two boards \n rms: {time_diff_rms}')
plt.xlabel('min_master - min_slave (ns)')
plt.ylabel("frequency")
plt.show()
