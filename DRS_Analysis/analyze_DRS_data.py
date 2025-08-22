import numpy as np
import re
import matplotlib.pyplot as plt
import argparse
import sys

np.set_printoptions(threshold=sys.maxsize)

print("I'm running")

"""parser = argparse.ArgumentParser(description='Process some input file.')
parser.add_argument('input_file', type=str, help='Path to the input file')
args = parser.parse_args()

input_file = args.input_file
print(f'Input file: {input_file}')"""

# f = open('test1.txt', 'r')
# f = open('test1_2ghz.txt', 'r')
with open('Run37_0.7GHz.txt', 'r') as f: #Readsfile
    lines = f.readlines()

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

##print(drs_master_lines[1][2])

#print(f'{len(drs_master_lines)=}')
#print(f'{len(drs_slave_lines)=}')

drs_master_data = []
drs_slave_data = []

for d in drs_master_lines: #Turns each line from the file into a usable list
    temp = []
    for l in d:
        s = l.split('|')
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']
        #print(s)
        temp.append(s)

    drs_master_data.append(temp)

drs_master_data = np.array(drs_master_data)


#print(f'{drs_master_data.shape=}')

for d in drs_slave_lines:
    temp = []
    for l in d:
        s = l.split('|')
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']
    
        temp.append(s)

    drs_slave_data.append(temp)

drs_slave_data = np.array(drs_slave_data)
# print(f'{drs_slave_data.shape=}')
#print(drs_master_data)
#print(drs_master_data[1, :, 2])

"""for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2])
   
    #print(f'{i}={min_index}')

    if drs_master_data[i, min_index, 2] < -10:
        print(drs_master_data[i, min_index, 2])"""

temp_time_diff_hist = [] #Something is wrong here. It is not finding the minimum on the slave board and its not finding the time difference its finding the voltage difference
for i in range(len(drs_master_data)):

    print(drs_master_data[i, : ,2])

    """
    min_index = np.argmin(drs_master_data[i, :, 2])
    min_index_slave = np.argmin(drs_slave_data[i, :, 2])
    #print(f'{i}={min_index}')

    if abs(drs_master_data[i, min_index, 2]) > 200: 
        min_time_master = drs_master_data[i, min_index, 1]
    #print(f'{i} = {min_time_master}')
    #print(f'{i} = {min_index_slave}')
        min_time_slave = drs_slave_data[i, min_index, 1]
    #print(f'{i}= {min_time_slave}')

        time_diff = min_time_master - min_time_slave
    #print(f'{i}={time_diff}')
        temp_time_diff_hist.append(time_diff)

mean_time_diff = np.mean(temp_time_diff_hist)
#print(mean_time_diff)
"""
time_diff_hist = [] #Something is wrong here. It is not finding the minimum on the slave board and its not finding the time difference its finding the voltage difference
"""for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2])
    #print(f'{i}={min_index}')

    
    min_time_master = drs_master_data[i, min_index, 1]
    #print(f'{i} = {min_time_master}')

    
    min_index_slave = np.argmin(drs_slave_data[i, :, 2])
    #print(f'{i} = {min_index_slave}')

    min_time_slave = drs_slave_data[i, min_index, 1] + mean_time_diff
    #print(f'{i}= {min_time_slave}')

    time_diff = min_time_master - min_time_slave
    #print(f'{i}={time_diff}')
    time_diff_hist.append(time_diff)"""

"""plt.hist(temp_time_diff_hist, bins = 200)
plt.axvline(x=6, color='red', linestyle = '--', label = 'x=6')
plt.axvline(x=-6, color='red', linestyle = '--', label = 'x=-6')
plt.xlim(-50,50)
plt.title('Timing difference across two boards')
plt.xlabel('min_master - min_slave (ns)')
plt.ylabel("frequency")
plt.show()"""


"""for i in range(len(drs_master_data)):
     plt.plot(drs_master_data[i, :, 1], drs_master_data[i, :, 2], label=f'Master ch 1')
     plt.plot(drs_slave_data[i, :, 1], drs_slave_data[i, :, 2], label=f'Slave ch 1')
     plt.title(f'DRS Oscilloscope event {i}')
     plt.xlabel('Time (ns)')
     plt.ylabel('Voltage (mV)')
     plt.grid()
     plt.legend()
     plt.show()"""

#Original setup
