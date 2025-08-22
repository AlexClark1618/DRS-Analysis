import csv
import numpy as np
import matplotlib.pyplot as plt

muon_trig_data_data = "M1scinttest200000.csv"

with open(muon_trig_data_data, 'r') as file:

    reader = csv.reader(file)

    frequency_list = []
    for row in reader:
        frequency_list.append(row[1])

    frequency_list = frequency_list[10:101]
    
frequency_list = list(map(int, frequency_list))

voltage_list = np.arange(0,1800,20)

fig, ax1 = plt.subplots()

# Plot the first graph on the left y-axis
ax1.bar(voltage_list, frequency_list, width=20, align='edge', edgecolor='black')
ax1.set_xlabel('Voltage (mV)')
ax1.set_ylabel('Counts', color='black')
ax1.tick_params(axis='y', labelcolor='blue')

#plt.axvline(x=3, color='r', linestyle= '--', label= "Trigger Threshold (3mV)")

plt.title("Muon Trigger SiPM Board Events Spectrum (Rate = 0.629Hz)")
plt.legend()

plt.show()