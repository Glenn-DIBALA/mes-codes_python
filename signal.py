# -*- coding: utf-8 -*-
"""
Created on Wed Sep 17 11:23:19 2025

@author: utilisateur
"""

import numpy as np
import matplotlib.pyplot as plt


Fe=1000.0 #fréquence echantillonnage (HZ)
N=128     #nombre  de ppoint
T_total =N/Fe   #durée totale (s)
dt= 1/Fe # pas de temps (s), periode d'éch
df= Fe/N # pas de freq (hz)

# parametres signal
a=1 # amplitude
fo= 400.0 #fréquence du sinus (HZ)
# signal sinus
t=np.arange(0,T_total,dt)
f=np.arange(0,Fe,df)
signal=np.sin(a*2*np.pi*fo*t)

# Trace sinus

plt.subplot(1,2,1)
plt.plot(t,signal)
plt.xlabel("t (s)")
plt.xlim(0,0.02)
plt.ylabel("Amplitude")
plt.title("signal sinus temporel")
plt.grid(True)
plt.show()


# Transformée de fourier DFT
dft_signal=np.zeros(N,dtype=complex)
m=np.arange(N)
for i in range(N):
    dft_signal[i]=np.sum(signal*np.exp(-2j*np.pi*i*m/N))
dft_amplitude=abs(dft_signal)

# transformée de fourier discrete (DFT via FFT)
 # Trace spectre
 
plt.figure(figsizer=(12,5))
plt.subplot(1,2,1)
plt.xlabel("Fréquence (HZ)")
plt.ylabel("Amplitude")
plt.title("Spectre en amplitude")
plt.gride(True)
plt.tight_layout()
plt.show()
