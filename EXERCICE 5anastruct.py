# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 01:42:12 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
a=float(input("entrer la valeur de a:"))
L=float(input("entrer la valeur de L:"))
ss.add_element(location=[[0,0],[a,0]])
ss.add_element(location=[[a,0],[L+a,0]])
ss.add_element(location=[[L+a,0],[L+2*a,0]])
ss.add_support_hinged(node_id=2)
ss.point_load(node_id=1,Fy=500)
ss.add_support_roll(node_id=3)
ss.point_load(node_id=4,Fy=500)
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_bending_moment()
ss.get_element_results()
resultats=ss.get_element_results()
print(resultats)

