# -*- coding: utf-8 -*-
"""
Created on Mon Oct 19 21:45:47 2026

@author: utilisateur
"""
import numpy as np
from anastruct import SystemElements
ss=SystemElements()
m,g=77,9.81 #kg m/s**2
e,D=0.0025,0.05 #m m
d,E=D-2*e,70e9 #m N/m**2
A,I=(np.pi/4)*(D**2-d**2),(np.pi/64)*(D**4-d**4)
p=6*m*g
x=[0,0.25,0.3,0.75,1.2,1.25,1.5]
for i in range(len(x)-1):
    ss.add_element(location=[[x[i],0],[x[i+1],0]],EA=E*A,EI=E*I)
ss.add_support_hinged(node_id=3)
ss.add_support_hinged(node_id=5)
ss.point_load(node_id=2,Fy=-p)
ss.point_load(node_id=4,Fy=-p)
ss.point_load(node_id=6,Fy=-p)
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_axial_force()
ss.show_shear_force()
ss.show_bending_moment()
ss.show_displacement()