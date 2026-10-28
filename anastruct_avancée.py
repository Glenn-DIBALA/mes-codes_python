# -*- coding: utf-8 -*-
"""
Created on Wed Oct 28 19:23:13 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
ss.add_element(location=[[0,0],[0,2]])
ss.add_support_fixed(node_id=1)
ss.point_load(node_id=2,Fx=5000)
ss.add_element(location=[[0,2],[0,4]])
ss.add_element(location=[[0,4],[3,4]])
ss.add_support_roll(node_id=4)
ss.add_element(location=[[3,4],[4,4]])
ss.add_internal_hinge(node_id=5)
ss.add_internal_hinge(node_id=3)
ss.q_load(element_id=[3,4],q=-2000,direction="y")
ss.add_element(location=[[4,4],[6,4]])
ss.add_support_roll(node_id=6)
ss.add_element(location=[[6,4],[7,4]])
ss.point_load(node_id=7,Fy=-10000)
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_axial_force()
ss.show_shear_force()
ss.show_bending_moment()
ss.show_displacement()

