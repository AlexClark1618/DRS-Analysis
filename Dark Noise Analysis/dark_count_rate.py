import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
import numpy as np
import math

def fit_func(x, A, B, C, D):
    y = A*np.exp(-1*B*x + C) + D
    return y

def fit_func2(x, A, B, C, D):
    y = A*x*np.exp(((-1*B*x) + C)) + D
    return y

dc_voltage_list = np.array([1,2,2.5,3,4,5,10,15,20,30,50])
dc_rate = np.array([(753/60), (444/60), (20/180), (1/180), (1/300), (1/600), 0, 0 , 0 ,0,0])

m_voltage_list = np.array([1, 2, 5, 10, 15, 20, 30, 50])
muon_rate = np.array([(685/60), (540/60), (265/60), (88/60), (180/600), (13/60), (4/60), (4/180)])

difference_rate = np.array([(685/60)-(753/60), (540/60)-(444/60), (265/60), (88/60), (180/600), (13/60), (4/60), (4/180)])

#DC Fit
guess = [12,1,0,0]
parameters, covariance = curve_fit(fit_func, dc_voltage_list, dc_rate, p0=guess)
fit_A = parameters[0]
fit_B = parameters[1]
fit_C = parameters[2]
fit_D = parameters[3]

fit_dc = fit_func(dc_voltage_list, fit_A,fit_B,fit_C,fit_D)

#Muon fit
guess = [11, 1, 0, 0]
parameters, covariance = curve_fit(fit_func, m_voltage_list, muon_rate, p0=guess)
fit_A = parameters[0]
fit_B = parameters[1]
fit_C = parameters[2]
fit_D = parameters[3]

fit_muon = fit_func(m_voltage_list, fit_A, fit_B, fit_C, fit_D)

#Difference Fit
guess = [10, 1, 0, 0]
parameters, covariance = curve_fit(fit_func2, m_voltage_list, difference_rate, p0=guess)
fit_A = parameters[0]
fit_B = parameters[1]
fit_C = parameters[2]
fit_D = parameters[3]

fit_diff = fit_func2(m_voltage_list, fit_A, fit_B, fit_C, fit_D)

#plt.plot(dc_voltage_list, dc_rate, 'o', label='data')
plt.plot(dc_voltage_list, fit_dc, '-', label='Dark Count Rate vs Trigger Voltage')

#plt.plot(m_voltage_list, muon_rate, 'o', label='data')
plt.plot(m_voltage_list, fit_muon, '-', label='Total Rate vs Trigger Voltage')

plt.plot(m_voltage_list, difference_rate, label='Rate Difference')
#plt.plot(m_voltage_list, fit_diff, '-', label='fit')

#plt.xscale('log')
plt.xlabel("Voltage (mV)")
plt.ylabel("Rate (Hz)")
plt.title("Muon Trigger Rate Measurements")
plt.legend()
plt.show()

