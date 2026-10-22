# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 17:32:51 2026

@author: utilisateur
"""
from anastruct import SystemElements
ss=SystemElements()
L=float(input("entrer la longueur:"))
X=float(input("entrer le module d'young:"))
k=float(input("entrer la charge:"))
I = float(input("entrer le moment quadratique I_G3 :"))
ss.add_element(location=[[0,0],[L,0]],EI=X*I)
ss.add_support_fixed(node_id=1)
ss.add_support_fixed(node_id=2) #pour déclarer l'encastrement
ss.q_load(element_id=1,q=-k) #pour déclarer une charge linéique
ss.show_structure() #permet de voir toute la structure
ss.solve() #permet de calculer
ss.show_reaction_force() #donner la solution des réactions d'appuis
ss.show_bending_moment() #donne le résultat du moment fléchissant
ss.show_displacement() #donne la déformée de la structure
ss.show_axial_force() #effort normal
ss.show_shear_force() #effort trachant 