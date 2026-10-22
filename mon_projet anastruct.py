# -*- coding: utf-8 -*-
"""
Created on Sat Oct 17 14:56:35 2026

@author: utilisateur
"""
import numpy as np
from anastruct import SystemElements
ss=SystemElements()
avec_AD=input("voulez vous le tube AD oui/non:")
cas=int(input("cas de charge(1=9g avant, 2=6g linéaire):"))
m,g=77,9.81 #kg et m/s**2
E,D1,D2=70e9,0.03,0.04 #N/m**2,m,m
L_CD,e=0.340,0.002 #m,m
L_AC,L_AD,L_DB=np.sqrt((0.080**2)+(0.420**2)),np.sqrt((0.420**2)+(0.420**2)),np.sqrt((0.080**2)+(0.420**2))
A1=np.pi*e*(D1-e) #m**2
A2=np.pi*e*(D2-e) #m**2
EA1,EA2=E*A1,E*A2 #N
d1,d2=D1-2*e,D2-2*e #m
I1,I2=np.pi/64*(D1**4-d1**4),np.pi/64*(D2**4-d2**4) #m**4
EI1,EI2=E*I1,E*I2 #Nm**2
k=("AD",4,A1,I1,D1/2,EI1,L_AD)
#Définir la barre
barres=[("CD",1,A2,I2,D2/2,EI2,L_CD)
        ,("AC",2,A1,I1,D1/2,EI1,L_AC),("DB",3,A1,I1,D1/2,EI1,L_DB)]

ss.add_element(location=[[0,0 ],[0.340,0]],EA=EA2,EI=EI2)
ss.add_element(location=[[0,0],[-0.080,-0.420 ]],EA=EA1,EI=EI1)
ss.add_element(location=[[0.340,0],[0.420,-0.420]],EA=EA1,EI=EI1)
ss.add_support_hinged(node_id=3)
ss.add_support_hinged(node_id=4)
if cas==1:
    ss.point_load(node_id=1,Fx=9*m*g)
elif cas==2:
    ss.q_load(element_id=1,q=-(6*m*g)/L_CD,direction="y")
else:
    print("choisi soit 1 ou 2")
    raise SystemExit
if avec_AD=="oui":
    ss.add_element(location=[[-0.080,-0.420],[0.340,0]],EA=EA1,EI=EI1)
    barres.append(k)
elif avec_AD=="non":
    pass
else:
    print("choisir oui/non minuscule")
    raise SystemExit
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_axial_force()
ss.show_shear_force()
ss.show_bending_moment()
ss.show_displacement()


print("cas",cas)
for nom,num,A,I,v,EI,L_f in barres:
  resultats=ss.get_element_results(element_id=num)
  N=max((resultats["Nmin"]),(resultats["Nmax"]))
  M=max((resultats["Mmin"]),(resultats["Mmax"]))
  sigma_N=N/A/1e6
  sigma_M=M*v/I/1e6
  sigma=sigma_N+sigma_M
  Fcr=((np.pi**2*EI)/(L_f**2))
  print(f"{nom}:|N|={N} N | |Mf|={M} N.m | sigma_N={sigma_N} Mpa |sigma_M={sigma_M} Mpa | sigma={sigma} Mpa | Fcr={Fcr}")


