import csv
import numpy as np
import matplotlib.pyplot as plt

dark_noise_data = "M12mvdc(2)00000.csv"

with open(dark_noise_data, 'r') as file:

    reader = csv.reader(file)

    frequency_list = []
    for row in reader:
        frequency_list.append(row[1])

    frequency_list = frequency_list[17::]
    
frequency_list = list(map(int, frequency_list))

voltage_list = np.arange(0,8,0.1)

#Dark count rate

#dcr_list = [x/60 for x in frequency_list]


fig, ax1 = plt.subplots()

# Plot the first graph on the left y-axis
ax1.bar(voltage_list, frequency_list, width=0.1, align='edge', edgecolor='black')
ax1.set_xlabel('Voltage (mV)')
ax1.set_ylabel('Counts', color='black')
ax1.tick_params(axis='y', labelcolor='blue')

plt.axvline(x=2, color='r', linestyle= '--', label= "Trigger Threshold (2mV)")
# Create a second y-axis sharing the same x-axis
"""ax2 = ax1.twinx()

# Plot the second graph on the right y-axis
ax2.plot(voltage_list, dcr_list, color='red')
ax2.set_ylabel('Rate (Hz)', color='black')
ax2.tick_params(axis='y', labelcolor='red')"""

plt.title("Dark Count Voltage Spectrum \n Rate = 0.33 Hz")
plt.legend()
plt.show()

