# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 21:32:33 2022

@author: staaf
"""

import string 
  
def counting_letters(stringinput):  
    upper = 0
    lower = 0
    for char in stringinput:
        if char in string.ascii_uppercase:
            upper += 1
        if char in string.ascii_lowercase:
            lower += 1
    return print(f"Upper letters: {upper}, Lower letters: {lower}")        
     
counting_letters("hello Hey, What is your Stupid Name")    
    


