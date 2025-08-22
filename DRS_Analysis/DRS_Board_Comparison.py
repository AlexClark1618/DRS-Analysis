import numpy as np
import matplotlib.pyplot as plt

print("I'm running!")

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

def min_voltage(data):

    R1_min_voltage_list = []
    L1_min_voltage_list = []

    for event in range(1, len(drs_slave1_data)):

        L1_min_voltage_list.append(min(drs_slave1_data[event][:,2]))
        R1_min_voltage_list.append(min(drs_slave1_data[event][:,3]))

    return L1_min_voltage_list, R1_min_voltage_list

# Load the data from the text file
'''Run237- Trigger 1R -50mV Threshold'''
drs_data_file = 'Run237.txt' 

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1002'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)


'''Run238- Trigger 1L -50mV Threshold'''
drs_data_file = 'Run238.txt' #Trigger 1R at -50mV Threshold

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1002'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)


'''Run239- Trigger 2R -50mV Threshold'''
drs_data_file = 'Run239.txt' #Trigger 1R at -50mV Threshold

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1002'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)

'''Run241- Trigger 2L -50mV Threshold'''
drs_data_file = 'Run240.txt' #Trigger 1R at -50mV Threshold

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1002'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)

'''Run242- Trigger 3R -50mV Threshold'''
drs_data_file = 'Run241.txt' #Trigger 1R at -50mV Threshold

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1003'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)


'''Run240- Trigger 3L -50mV Threshold'''
drs_data_file = 'Run242.txt' #Trigger 1R at -50mV Threshold

with open(drs_data_file, 'r') as f:
    lines = f.readlines()

drs_slave1_lines = [] # We dont care about the other boards

for i in range(len(lines)):
    if lines[i].startswith('Packet  1003'):
        drs_slave1_lines.append(lines[i+3:i+1027])  # Skips the first 8 lines
        continue

drs_slave1_data = parse_data(drs_slave1_lines)



print(np.mean(min_voltage(drs_slave1_data)[0]))
print(np.mean(min_voltage(drs_slave1_data)[1]))
