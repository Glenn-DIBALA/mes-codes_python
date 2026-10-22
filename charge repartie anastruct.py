# -*- coding: utf-8 -*-
"""
Created on Thu Oct 15 23:03:35 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
ss.add_element(location=[[0,0],[0,2]])
ss.add_support_fixed(node_id=1)
ss.q_load(element_id=1,q=-600,direction="y")
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_bending_moment()
ss.get_element_results()
resultats=ss.get_element_results()
print(resultats)