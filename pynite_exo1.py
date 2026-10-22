# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 00:27:30 2026

@author: utilisateur
"""
from Pynite import FEModel3D

m = FEModel3D()
m.add_node('A', 0, 0, 0)
m.add_node('B', 2, 0, 0)
m.add_material('Acier', E=210e9, G=81e9, nu=0.3, rho=7850)
m.add_section('Sec', A=1e-3, Iy=1e-6, Iz=1e-6, J=2e-6)
m.add_member('AB', 'A', 'B', 'Acier', 'Sec')
m.def_support('A', True, True, True, True, True, True)

m.add_node_load('B', 'MX', 300)

m.analyze()
print("Rotation de B autour de x :", m.nodes['B'].RX['Combo 1'])
print("Théorie C·L/(G·J)       :", 300*2/(81e9*2e-6))
