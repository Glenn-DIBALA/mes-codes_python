# -*- coding: utf-8 -*-
"""
Created on Mon Oct  5 19:39:16 2026

@author: utilisateur
"""
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0,2,10)
y=x**2
print(x)
plt.figure(figsize=(3,2))
plt.plot(x,y,c='red',lw=4,ls='--',label='quaratique')
#plt.scatter(x,y)
plt.plot(x,x**3,lw=2,label='cubique')
plt.title('figure 1')
plt.xlabel('axe x')
plt.ylabel('axe y')
plt.legend() 
plt.show()
plt.savefig('figure.png')

plt.subplot(2,1,1)
plt.plot(x,y,c='red')
plt.subplot(2,1,2)
plt.plot(x,x**3,ls='--')