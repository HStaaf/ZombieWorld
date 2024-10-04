# -*- coding: utf-8 -*-
"""
Created on Sun Aug 21 11:57:29 2022

@author: staaf
"""
import string



text = "hello there, my name is henrik, and I am a freak."
shift = 25

def cipher(text,shift):
    letters = string.ascii_lowercase
    mask = letters[shift:] + letters[:shift]
    trantab = str.maketrans(letters, mask)
    return print(text.translate(trantab))
    
    
cipher(text,shift)


