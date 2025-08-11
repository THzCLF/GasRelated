# -*- coding: utf-8 -*-
"""
Created on Wed Mar 12 09:36:39 2025

@author: jrr75166
"""

#%%
import matplotlib.pyplot as plt
import pandas as pd

#%%
#Simulation background parameters
backP = 1 #in Pa
backT = 300 #in K
M = 4.002602e-3 #molar mass of gas in kg/mol
R = 8.31446261815324 #assuming ideal gas law
#%%
#Background density
backrho = M *backP / (R * backT)

#%%
#calculating density values
def numberDensity(density):
    n1 = density/(M/6.02214076e23) #in m^-3
    n = n1*10**-6 #convert to cm^-3
    return n
#%%
#change these to the file paths for your data files
data1 = pd.read_csv(r"\\wsl.localhost\Ubuntu-24.04\home\jrr7516603\EPAC\gascell\current1mm\postProcessing\sampleDict\0.001\linex_T_mag(U)_p_rho.xy", delimiter = '\t', header = None)
data2 = pd.read_csv(r"\\wsl.localhost\Ubuntu-24.04\home\jrr7516603\EPAC\gascell\current3to6\postProcessing\sampleDict\0.001\linex_T_mag(U)_p_rho.xy", delimiter = '\t', header = None)
data3 = pd.read_csv(r"\\wsl.localhost\Ubuntu-24.04\home\jrr7516603\EPAC\gascell\current4to8\postProcessing\sampleDict\0.001\linex_T_mag(U)_p_rho.xy", delimiter = '\t', header = None)

#%%
#commented section is for normalised graphs to better see shape of up and downramps
x1 = data1[0] *1000
y1 = numberDensity(data1[4]-backrho)# /max(numberDensity(data1[4]-backrho))

x2 = data2[0] *1000
y2 = numberDensity(data2[4]-backrho)# /max(numberDensity(data2[4]-backrho))

x3 = data3[0] *1000
y3 = numberDensity(data3[4]-backrho)# /max(numberDensity(data3[4]-backrho))

#%%
fig,ax = plt.subplots()
ax.plot(x1,y1, color='blue', label='200-400um')
ax.plot(x2,y2,color='red', label='300-600um')
ax.plot(x3,y3,color='green', label='400-800um')
ax.set_xlabel('z coordinate (mm)')
ax.set_ylabel('normalised number density')
ax.set_title('longditudinal density profile of gas cell for various aperture widths')
#ax.set_xlim([-0.001,0.02])
ax.axvline(x=1,ymax=1,ymin=-0.1, color='orange', label='aperture entrance')
ax.axvline(x=-1, ymax=1,ymin=-0.1,color='orange')
#ax.axvline(x=0.0013,ymax=1,ymin=-0.1, color='blue',ls='--')
#ax.axvline(x=0.0015,ymax=1,ymin=-0.1, color='red',ls='--')
#ax.axvline(x=0.002,ymax=1,ymin=-0.1, color='green',ls='--')
#ax.axvline(x=-0.0015, ymax=1,ymin=-0.1,color='orange')
fig.legend(loc = 'center right')
#fig.savefig(r'C:\Users\jrr75166\Downloads\normalised gascell aperture width scan.png', bbox_inches = "tight")