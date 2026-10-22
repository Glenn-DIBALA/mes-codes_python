# -*- coding: utf-8 -*-
"""
Created on Wed Oct 14 23:16:11 2026

@author: utilisateur
"""
import matplotlib.pyplot as plt
import numpy as np
L=2
P=1000
RA=P/2
RB=P/2
print("la valeur de RA est:",RA)
print(f"la valeur de RB est:{RB}N")
#x=float(input("entre la valeur de x:"))
def moment(x):
 M=[]
 for i in x:
    if i<L/2:
        M_x=(P/2)*i
        M.append(M_x)
    else:
        M_x=(P/2)*(L-i)
        M.append(M_x)
 return M
#solution=moment(x)
#print(f"le moment est:{solution}")
x=np.linspace(0,L,100)
M=moment(x)
plt.plot(x,M,c='red',lw=3,label="px/2 ou p(L-x)/2")
plt.legend()
plt.title("moment fléchissant")
plt.xlabel("axe x")
plt.ylabel("axe y")
plt.grid(True)
plt.show()