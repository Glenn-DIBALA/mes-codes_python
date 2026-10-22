# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 16:07:59 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
ss.add_element(location=[[0,0],[0.3,0]])
ss.add_element(location=[[0.3,0],[0.3,-0.05]])
ss.add_element(location=[[0.3,-0.05],[0,-0.05]])
ss.add_support_fixed(node_id=1)
ss.add_support_fixed(node_id=4)
ss.point_load(node_id=2,Fy=-500)
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_bending_moment()
ss.get_element_results()
resultats=ss.get_element_results()
ss.show_displacement()
print(resultats)