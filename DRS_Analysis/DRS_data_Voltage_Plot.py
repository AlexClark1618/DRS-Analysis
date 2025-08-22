import numpy as np
import matplotlib.pyplot as plt
from General_DRS_Data_Reading import parse_drs_data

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

#Plot for single event
def plot_single_event(en: "event number"):
    plt.plot(drs_master_data[en, : , 1], drs_master_data[en, : , 3], label = f'Master Ch2')
    plt.plot(drs_slave_data[en, : , 1], drs_slave_data[en, : , 2], label = f'Slave Ch4')
    plt.title(f'Event: {en} \n Voltage vs Time')
    plt.xlabel('Time (ns)')
    plt.ylabel('Voltage (mV)')
    plt.grid()
    plt.legend()
    plt.show()

#Plots for range of events
def plot_multiple_events(se: "starting event", fe: "final event"):
    for i in range(se, fe):
        plt.plot(drs_master_data[i, : , 1], drs_master_data[i, : ,2], label = f'Master Ch1')
        plt.plot(drs_master_data[i, : , 1], drs_master_data[i, : ,3], label = f'Master Ch2')
        #plt.plot(drs_slave_data[i, : , 1], drs_slave_data[i, : , 4], label = f'Slave Ch1')
        plt.title(f'Event: {i} \n Voltage vs Time')
        plt.xlabel('Time (ns)')
        plt.ylabel('Voltage (mV)')
        plt.grid()
        plt.legend()
        plt.show()

if __name__ == "__main__":

    #en = 50
    #plot_single_event(en)

    se = 1
    fe = 15
    plot_multiple_events(se, fe)