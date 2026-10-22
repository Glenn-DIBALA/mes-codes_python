# -*- coding: utf-8 -*-
"""
Created on Sun Sep 13 00:36:26 2026

@author: utilisateur
"""
message=input("entrer votre mot:")
alphabet = "abcdefghijklmnopqrstuvwxyz"
#decalage=3
def cesar(message,decalage=-100):
    nouveau_mot=""
    for lettre in message:
      if lettre in alphabet:  
       position=alphabet.index(lettre)
       nouvelle_position=(position+decalage)%26
       nouvelle=alphabet[nouvelle_position]
       nouveau_mot=nouveau_mot+nouvelle
      else:
          nouveau_mot=nouveau_mot+lettre
    print(nouveau_mot)
cesar(message)
    
    