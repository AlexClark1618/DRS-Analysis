import numpy as np
import re
import matplotlib.pyplot as plt
import argparse

parser = argparse.ArgumentParser(description='Process some input file.')
parser.add_argument('input_file', type=str, help='Path to the input file')
args = parser.parse_args()

input_file = args.input_file
print(f'Input file: {input_file}')

# f = open('test1.txt', 'r')
# f = open('test1_2ghz.txt', 'r')
f = open(input_file, 'r')
lines = f.readlines()

drs_master_lines = []
drs_slave_lines = []

for i in range(len(lines)):
    if lines[i].startswith('Packet  1001'):
        drs_master_lines.append(lines[i+3:i+1027])
        # i += 1027
        continue
    
    if lines[i].startswith('Packet  1002'):
        drs_slave_lines.append(lines[i+3:i+1027])
        # i += 1027
        continue

print(f'{len(drs_master_lines)=}')
print(f'{len(drs_slave_lines)=}')

drs_master_data = []
drs_slave_data = []

for d in drs_master_lines:
    temp = []
    for l in d:
        s = l.split('|')
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']
        # print(s)
        temp.append(s)

    drs_master_data.append(temp)

drs_master_data = np.array(drs_master_data)
print(f'{drs_master_data.shape=}')

for d in drs_slave_lines:
    temp = []
    for l in d:
        s = l.split('|')
        s = [s[0].strip()] +  s[1].split(' ')
        s = [float(w) for w in s if w != '' and w != '\n']
        # print(s)
        temp.append(s)

    drs_slave_data.append(temp)

drs_slave_data = np.array(drs_slave_data)
# print(f'{drs_slave_data.shape=}')

time_diff_hist = []
for i in range(len(drs_master_data)):
    min_index = np.argmin(drs_master_data[i, :, 2])
    min_time_master = drs_master_data[i, min_index, 2]

    min_index_slave = np.argmin(drs_slave_data[i, :, 2])
    min_time_slave = drs_slave_data[i, min_index, 2]

    time_diff = min_time_master - min_time_slave
    # print(time_diff)
    time_diff_hist.append(time_diff)
plt.hist(time_diff_hist, bins = 200)
plt.axvline(x=6, color='red', linestyle = '--', label = 'x=6')
plt.axvline(x=-6, color='red', linestyle = '--', label = 'x=-6')
plt.xlim(-100,100)
plt.title('Timing difference across two boards')
plt.xlabel('min_master - min_slave (ns)')
plt.ylabel("frequency")
plt.show()
# for i in range(len(drs_master_data)):
#     plt.plot(drs_master_data[i, :, 1], drs_master_data[i, :, 2], label=f'Master ch 1')
#     plt.plot(drs_slave_data[i, :, 1], drs_slave_data[i, :, 2], label=f'Slave ch 1')
#     plt.title(f'DRS Oscilloscope event {i}')
#     plt.xlabel('Time (ns)')
#     plt.ylabel('Voltage (mV)')
#     plt.grid()
#     plt.legend()
#     plt.show()