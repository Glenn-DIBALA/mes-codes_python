# -*- coding: utf-8 -*-
"""
Created on Wed Aug 12 21:01:45 2026

@author: utilisateur
"""
d=1.65
e=1
def conver(e):
    print(f"{e} euro={d} dollar")
while e<16384:
    conver(e)
    e=e*2
    d=d*2
   