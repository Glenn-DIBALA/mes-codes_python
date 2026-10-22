# -*- coding: utf-8 -*-
"""
Created on Sun Oct 18 23:11:11 2026

@author: utilisateur
"""
import numpy as np
from anastruct import SystemElements

# ---------------------------------------------------------------
# Choix de l'étude
# ---------------------------------------------------------------
avec_AD = input("Avec la barre AD ? (o/n) : ")
cas = int(input("Cas de charge (1 = 9g avant, 2 = 6g bas) : "))

# ---------------------------------------------------------------
# Données
# ---------------------------------------------------------------
m, g = 77, 9.81                 # kg, m/s²
E, D1, D2 = 70e9, 0.03, 0.04    # Pa, m, m
L_CD, e = 0.340, 0.002          # m, m
Rp = 500                        # MPa, limite élastique du 7075

# Longueurs des barres (en mètres)
L_AC = np.sqrt(0.080**2 + 0.420**2)
L_AD = np.sqrt(0.420**2 + 0.420**2)
L_DB = np.sqrt(0.080**2 + 0.420**2)

# Sections : tubes creux
A1 = np.pi * e * (D1 - e)       # m², tube Ø30 (AC, DB, AD)
A2 = np.pi * e * (D2 - e)       # m², tube Ø40 (CD)
d1, d2 = D1 - 2*e, D2 - 2*e     # diamètres intérieurs
I1 = np.pi / 64 * (D1**4 - d1**4)   # m⁴
I2 = np.pi / 64 * (D2**4 - d2**4)   # m⁴
EA1, EA2 = E*A1, E*A2           # N
EI1, EI2 = E*I1, E*I2           # N.m²

# ---------------------------------------------------------------
# Structure (origine en C)
# Nœuds : 1 = C, 2 = D, 3 = A, 4 = B
# ---------------------------------------------------------------
ss = SystemElements()
ss.add_element(location=[[0, 0], [0.340, 0]], EA=EA2, EI=EI2)            # élément 1 : CD
ss.add_element(location=[[0, 0], [-0.080, -0.420]], EA=EA1, EI=EI1)      # élément 2 : AC
ss.add_element(location=[[0.340, 0], [0.420, -0.420]], EA=EA1, EI=EI1)   # élément 3 : DB
if avec_AD == "o":
    ss.add_element(location=[[-0.080, -0.420], [0.340, 0]], EA=EA1, EI=EI1)  # élément 4 : AD

ss.add_support_hinged(node_id=3)   # A
ss.add_support_hinged(node_id=4)   # B

# ---------------------------------------------------------------
# Chargement
# ---------------------------------------------------------------
if cas == 1:
    ss.point_load(node_id=1, Fx=9*m*g)
elif cas == 2:
    ss.q_load(element_id=1, q=-(6*m*g)/L_CD, direction="y")
else:
    print("Choisis soit 1 soit 2")
    raise SystemExit

# ---------------------------------------------------------------
# Calcul et diagrammes
# ---------------------------------------------------------------
ss.show_structure()
ss.solve()
ss.show_reaction_force()
ss.show_axial_force()
ss.show_shear_force()
ss.show_bending_moment()
ss.show_displacement()

# ---------------------------------------------------------------
# Résultats chiffrés
# ---------------------------------------------------------------
print(f"\n===== Cas {cas} | barre AD : {'oui' if avec_AD == 'o' else 'non'} =====")

ux_C = ss.get_node_results_system(node_id=1)["ux"]
print(f"Déplacement horizontal de C : {ux_C*1000:.2f} mm\n")

barres = [("CD", 1, A2, I2, D2/2, EI2, L_CD),
          ("AC", 2, A1, I1, D1/2, EI1, L_AC),
          ("DB", 3, A1, I1, D1/2, EI1, L_DB)]
if avec_AD == "o":
    barres.append(("AD", 4, A1, I1, D1/2, EI1, L_AD))

for nom, num, A, I, v, EI, L_f in barres:
    resultats = ss.get_element_results(element_id=num)

    # Résistance (questions 5 et 6)
    N = max(abs(resultats["Nmin"]), abs(resultats["Nmax"]))
    M = max(abs(resultats["Mmin"]), abs(resultats["Mmax"]))
    sigma_N = N / A / 1e6          # MPa
    sigma_M = M * v / I / 1e6      # MPa
    sigma = sigma_N + sigma_M
    s = Rp / sigma
    print(f"{nom} : |N| = {N:.0f} N | |Mf| = {M:.1f} N.m | sigma_N = {sigma_N:.1f} MPa | "
          f"sigma_M = {sigma_M:.1f} MPa | sigma = {sigma:.1f} MPa | s = {s:.2f}")

    # Flambement (question 7) : seulement si la barre est comprimée
    Fcr = np.pi**2 * EI / L_f**2
    N_comp = -resultats["Nmin"]    # positif si compression
    if N_comp > 0:
        print(f"     flambement : compression = {N_comp:.0f} N | Fcr = {Fcr:.0f} N | Fcr/N = {Fcr/N_comp:.1f}")
    else:
        print("     flambement : barre en traction, pas de risque")
