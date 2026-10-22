# -*- coding: utf-8 -*-
"""
Created on Sun Oct 11 17:59:51 2026

@author: utilisateur
"""
import numpy as np


def legendre(n, x):
    """P_n(x) par la relation de récurrence de Bonnet (stable numériquement)."""
    if n == 0:
        return 1.0
    p_prec, p = 1.0, x
    for k in range(1, n):
        p_prec, p = p, ((2 * k + 1) * x * p - k * p_prec) / (k + 1)
    return p


def derive_legendre(n, x):
    """P_n'(x) = n (x P_n - P_{n-1}) / (x^2 - 1), valable pour x != ±1."""
    if abs(x) == 1:
        raise ValueError("La dérivée n'est pas calculable en x = -1 ou x = 1 avec cette formule")
    return n * (x * legendre(n, x) - legendre(n - 1, x)) / (x**2 - 1)


def newton(n, x0, epsilon, max_iter=100):
    """Racine de P_n par Newton à partir de x0."""
    for _ in range(max_iter):
        d = derive_legendre(n, x0)
        if d == 0:
            raise ZeroDivisionError("Dérivée nulle pendant Newton")
        x1 = x0 - legendre(n, x0) / d
        if abs(x1 - x0) <= epsilon:
            return x1
        x0 = x1
    raise RuntimeError("Newton n'a pas convergé")


def gauss_legendre(f, a, b, n, epsilon=1e-14):
    racines, poids = [], []
    for i in range(1, n + 1):
        x_init = np.cos(np.pi * (i - 0.25) / (n + 0.5))   # estimation initiale classique
        x = newton(n, x_init, epsilon)
        racines.append(x)
        poids.append(2 / ((1 - x**2) * derive_legendre(n, x) ** 2))

    I = 0.0
    for x, w in zip(racines, poids):
        X = (a + b) / 2 + (b - a) / 2 * x      # passage de [-1,1] à [a,b]
        I += w * f(X)
    return (b - a) / 2 * I


if __name__ == "__main__":
    n = int(input("entrer le degre du polynome : "))
    epsilon = float(input("entrer la precision : "))
    a = float(input("entrer la borne inferieure : "))
    b = float(input("entrer la borne superieure : "))

    def f(x):
        return x**2

    print(f"I = {gauss_legendre(f, a, b, n, epsilon)}")
