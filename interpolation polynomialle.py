# -*- coding: utf-8 -*-
"""
Created on Sun Oct 11 19:03:46 2026

@author: utilisateur
"""
N = int(input("Entrer le nombre de points :"))

x = []
y = []

x_0 = float(input("Entrer la première abscisse :"))
y_0 = float(input("Entrer la première ordonnée :"))

x.append(x_0)
y.append(y_0)

for i in range(1, N):
    while True:
        x_i = float(input("Entrer l'abscisse :"))
        doublon = False

        for valeur in x:
            if x_i == valeur:
                doublon = True

        if doublon:
            print("Erreur : cette abscisse existe déjà. Réessayez.")
        else:
            break

    y_i = float(input("Entrer l'ordonnée :"))
    x.append(x_i)
    y.append(y_i)

X=float(input("entrer la valeur qu'on veut estimer:"))
def Lagrange(N,X,x):
    L=[]
    for i in range(N):
        produit=1
        for j in range(N):
         if j!=i:
          produit=produit*(X-x[j])/(x[i]-x[j])
        L.append(produit)
    return L
L=Lagrange(N,X,x)
P=0
for k in range(N):
    P+=y[k]*L[k]
print(f"la fonction estimée est:{P}")
        