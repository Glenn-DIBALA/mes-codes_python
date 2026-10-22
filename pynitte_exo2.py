# -*- coding: utf-8 -*-
"""
Created on Fri Oct 16 00:29:19 2026

@author: utilisateur
"""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from Pynite import FEModel3D

L = 2
Tx = 300   # couple suivant x (torsion)

# --- Calcul PyNite ---
m = FEModel3D()
m.add_node('A', 0, 0, 0)
m.add_node('B', L, 0, 0)
m.add_material('Acier', E=210e9, G=81e9, nu=0.3, rho=7850)
m.add_section('Sec', A=1e-3, Iy=1e-6, Iz=1e-6, J=2e-6)
m.add_member('AB', 'A', 'B', 'Acier', 'Sec')
m.def_support('A', True, True, True, True, True, True)
m.add_node_load('B', 'MX', Tx)
m.analyze()

phi = m.nodes['B'].RX['Combo 1']
print("Rotation de B autour de x :", phi)

# --- Figure comme l'énoncé ---
fig, ax = plt.subplots(figsize=(8, 3))
ax.add_patch(Rectangle((-0.1, -0.3), 0.1, 0.6, hatch='////', fill=False))  # encastrement
ax.plot([0, L], [0, 0], 'k', lw=3)                                            # poutre

for dy in (-0.025, 0.025):                                                    # double flèche
    ax.plot([L, L + 0.4], [dy, dy], 'r', lw=2)
ax.add_patch(Polygon([[L + 0.4, -0.08], [L + 0.4, 0.08], [L + 0.6, 0]], color='r'))

ax.text(0.03, 0.08, 'A', fontsize=12)
ax.text(L - 0.1, 0.08, 'B', fontsize=12)
ax.text(L + 0.35, 0.15, f'Tx = {Tx}', color='r', fontsize=12)
ax.annotate('', xy=(L, -0.4), xytext=(0, -0.4), arrowprops=dict(arrowstyle='<->'))
ax.text(L / 2, -0.35, 'L', ha='center', fontsize=12)

ax.set_title(f'Rotation de B autour de x : {phi:.3e} rad')
ax.set_xlim(-0.4, L + 1); ax.set_ylim(-0.6, 0.6)
ax.set_aspect('equal'); ax.axis('off')
plt.show()
# --- Réactions à l'encastrement A ---
A = m.nodes['A']
for nom in ['RxnFX', 'RxnFY', 'RxnFZ', 'RxnMX', 'RxnMY', 'RxnMZ']:
    print(nom, "=", getattr(A, nom)['Combo 1'])

# --- Efforts internes en un point (x = 1 m depuis A) ---
b = m.members['AB']
print("Torsion T(1)  =", b.torque(1.0, 'Combo 1'))
print("Moment Mz(1)  =", b.moment('Mz', 1.0, 'Combo 1'))
print("Effort Fy(1)  =", b.shear('Fy', 1.0, 'Combo 1'))

# --- Diagrammes (comme anastruct) ---
b.plot_torque('Combo 1')          # moment de torsion
b.plot_moment('Mz', 'Combo 1')    # moment fléchissant (aussi 'My')
b.plot_shear('Fy', 'Combo 1')     # effort tranchant (aussi 'Fz')
b.plot_axial('Combo 1')           # effort normal
b.plot_deflection('dy', 'Combo 1')

# --- Ou récupérer les valeurs pour faire ton propre tracé ---
x, T = b.torque_array(20, 'Combo 1')