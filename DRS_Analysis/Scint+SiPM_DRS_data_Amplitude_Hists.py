import numpy as np
import matplotlib.pyplot as plt

#Task: Bin voltage mins of all DRS Channels

print("I'm running!")

drs_data_file = "Run139.txt"

with open(drs_data_file, 'r') as f: #Readsfile
    lines = f.readlines()

print("Done reading lines")    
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

print("Done creating master and slave lists")

#Check:
#print(f'dml: {drs_master_lines[1]}') 
#print(drs_slave_lines)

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

print("Done parsing data")

#print(f'Master: {drs_master_data}')
#print(f'Slave: {drs_slave_data}')

voltage_threshold = 30 #mV

#Master channels
drs_master_channel_data = {}
drs_master_data_min_ch1 = []
drs_master_data_min_ch2 = []
drs_master_data_min_ch3 = []
drs_master_data_min_ch4 =[]

for i in range(0, len(drs_master_data), 1):
    ch_num = [2,3,4,5]
    for j in ch_num:
        drs_master_channel_data[f"drs_master_data_ch{j-1}"] = []
        #temp_list = drs_master_data[i,:,j]

        for v in drs_master_data[i,:,j]:
            #if abs(v)>voltage_threshold: (Note: Be better to deal with this later or else encounter value errors from no valid min)
            drs_master_channel_data[f"drs_master_data_ch{j-1}"].append(v)
        
    drs_master_data_min_ch1.append(min(drs_master_channel_data[f"drs_master_data_ch{1}"])) 
    drs_master_data_min_ch2.append(min(drs_master_channel_data[f"drs_master_data_ch{2}"])) 
    drs_master_data_min_ch3.append(min(drs_master_channel_data[f"drs_master_data_ch{3}"]))
    drs_master_data_min_ch4.append(min(drs_master_channel_data[f"drs_master_data_ch{4}"]))

#print(f'before: {drs_master_data_min_ch1}')
#print(len(drs_master_data_min_ch1))

#Filtering based on voltage threshold
drs_master_data_min_ch1 = [v for v in drs_master_data_min_ch1 if abs(v)>voltage_threshold]
drs_master_data_min_ch2 = [v for v in drs_master_data_min_ch2 if abs(v)>voltage_threshold]
drs_master_data_min_ch3 = [v for v in drs_master_data_min_ch3 if abs(v)>voltage_threshold]
drs_master_data_min_ch4 = [v for v in drs_master_data_min_ch4 if abs(v)>voltage_threshold]

#print(drs_master_data_min_ch1)
#print(len(drs_master_data_min_ch1))

#Slave channels
drs_slave_channel_data = {}
drs_slave_data_min_ch1 = []
drs_slave_data_min_ch2 = []
drs_slave_data_min_ch3 = []
drs_slave_data_min_ch4 =[]

for i in range(0, len(drs_slave_data), 1): #Too much data, split in half
    ch_num = [2,3,4,5]
    for j in ch_num:
        drs_slave_channel_data[f"drs_slave_data_ch{j-1}"] = []
        #temp_list = drs_master_data[i,:,j]

        for v in drs_slave_data[i,:,j]:
            #if abs(v)>voltage_threshold: (Note: Be better to deal with this later or else encounter value errors from no valid min)
            drs_slave_channel_data[f"drs_slave_data_ch{j-1}"].append(v)
        
    drs_slave_data_min_ch1.append(min(drs_slave_channel_data[f"drs_slave_data_ch{1}"])) 
    drs_slave_data_min_ch2.append(min(drs_slave_channel_data[f"drs_slave_data_ch{2}"])) 
    drs_slave_data_min_ch3.append(min(drs_slave_channel_data[f"drs_slave_data_ch{3}"]))
    drs_slave_data_min_ch4.append(min(drs_slave_channel_data[f"drs_slave_data_ch{4}"])) #SiPM

#Filtering based on voltage threshold
drs_slave_data_min_ch1 = [v for v in drs_slave_data_min_ch1 if abs(v)>voltage_threshold]
drs_slave_data_min_ch2 = [v for v in drs_slave_data_min_ch2 if abs(v)>voltage_threshold]
drs_slave_data_min_ch3 = [v for v in drs_slave_data_min_ch3 if abs(v)>voltage_threshold]
drs_slave_data_min_ch4 = [v for v in drs_slave_data_min_ch4 if abs(v)>20]

print("Done finding min voltages")

#drs_master_data_min_ch4 = [v for v in drs_master_data_min_ch4 if abs(v)>voltage_threshold] Ignore

bin_edges = list(range(-500,1,50))

fig1, axs1 = plt.subplots(2, 2, figsize=(10, 8))

# Master Histograms
axs1[0,0].hist(drs_master_data_min_ch1, bins=bin_edges, color='blue')
axs1[0,0].set_xlabel("Minimum Voltage")
axs1[0,0].set_ylabel("Frequency")
axs1[0,0].set_title(f"Master - Ch1 \n Mean = {np.mean(drs_master_data_min_ch1)}")

axs1[0,1].hist(drs_master_data_min_ch2, bins=bin_edges, color='red')
axs1[0,1].set_xlabel("Minimum Voltage")
axs1[0,1].set_ylabel("Frequency")
axs1[0,1].set_title(f"Master - Ch2 \n Mean = {np.mean(drs_master_data_min_ch2)}")

axs1[1,0].hist(drs_master_data_min_ch3, bins=bin_edges, color='green')
axs1[1,0].set_xlabel("Minimum Voltage")
axs1[1,0].set_ylabel("Frequency")
axs1[1,0].set_title(f"Master - Ch3 \n Mean = {np.mean(drs_master_data_min_ch3)}")

axs1[1,1].hist(drs_master_data_min_ch4, bins=bin_edges, color='purple')
axs1[1,1].set_xlabel("Minimum Voltage")
axs1[1,1].set_ylabel("Frequency")
axs1[1,1].set_title(f"Master - Ch4 \n Mean = {np.mean(drs_master_data_min_ch4)}")

plt.tight_layout()
plt.show()

#Slave Histograms
SiPM_bin_edges = list(range(-100,0,20))

fig2, axs2 = plt.subplots(2, 2, figsize=(10, 8))

axs2[0, 0].hist(drs_slave_data_min_ch1, bins=bin_edges, color='blue')
axs2[0,0].set_xlabel("Minimum Voltage")
axs2[0,0].set_ylabel("Frequency")
axs2[0, 0].set_title(f"Slave - Ch1: \n Mean = {np.mean(drs_slave_data_min_ch1)}")

axs2[0, 1].hist(drs_slave_data_min_ch2, bins=bin_edges, color='red')
axs2[0,1].set_xlabel("Minimum Voltage")
axs2[0,1].set_ylabel("Frequency")
axs2[0, 1].set_title(f"Slave - Ch2 \n Mean = {np.mean(drs_slave_data_min_ch2)}")

axs2[1, 0].hist(drs_slave_data_min_ch3, bins=bin_edges, color='green')
axs2[1,0].set_xlabel("Minimum Voltage")
axs2[1,0].set_ylabel("Frequency")
axs2[1, 0].set_title(f"Slave - Ch3:  \n Mean = {np.mean(drs_slave_data_min_ch3)}")

axs2[1, 1].hist(drs_slave_data_min_ch4, bins=SiPM_bin_edges, color='purple')
axs2[1,1].set_xlabel("Minimum Voltage")
axs2[1,1].set_ylabel("Frequency")
axs2[1, 1].set_title(f"Slave - Ch4 (SiPM) \n Mean = {np.mean(drs_slave_data_min_ch4)}")

plt.tight_layout()
plt.show()
