# -*- coding: utf-8 -*-
"""
Created on Tue Sep  8 18:58:43 2026

@author: utilisateur
"""
import numpy as np
nombre=input("entrer un nombre:")
def convertir_degre(n):
    conv=[]
    for i in range(len(nombre)):
      if nombre[i].isdigit():
          conv.append(float(nombre[i]))
    degre=conv[0]*10+conv[1]
    minute=conv[2]*10+conv[3]
    seconde=conv[4]*10+conv[5]
    cal=np.pi/180*(degre+minute/60+seconde/3600)
    print(cal)
convertir_degre(nombre)