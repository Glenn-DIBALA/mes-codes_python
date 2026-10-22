# -*- coding: utf-8 -*-
"""
Created on Thu Oct 15 16:31:22 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
ss.add_element(location=[[0,0],[1,0]])
ss.add_element(location=[[1,0],[2,0]])
#print("Identifiant du dernier nœud :", ss.id_last_node)
#print("Informations sur les nœuds :", ss.node_map)
#print("Informations sur les éléments :", ss.element_map)
ss.add_support_hinged(node_id=1) #pour ajouter l'articulation
ss.add_support_roll(node_id=3) #pour ajouter l'appui simple
ss.point_load(node_id=2,Fy=-1000)
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_bending_moment()
ss.get_element_results()
resultats=ss.get_element_results()
print(resultats)