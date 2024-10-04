# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 21:32:33 2022

@author: staaf
"""

import string
import random

def generate_password():
    available_chars = [chr(char) for char in range(33, 127)]
    upper_letters = list(string.ascii_uppercase)
    lower_letters = list(string.ascii_lowercase)
    numbers = [str(n) for n in range(0,10)]

    strong_password = False
    while strong_password == False:
        upper_check  = []
        number_check = []
        symbol_check = []
        new_password = ""
        password_length = random.randint(13,15)
        for i in range(password_length):
            new_char = available_chars[random.randint(0,len(available_chars)-1)]
            new_password += new_char
            if new_char in upper_letters:
                upper_check.append(new_char)
            elif new_char in numbers:
                number_check.append(new_char)
            elif new_char not in upper_letters and new_char not in lower_letters and new_char not in numbers:
                symbol_check.append(new_char)
            
        print(new_password)
        if len(upper_check) != 0 and len(number_check) !=0 and len(symbol_check) !=0:
            return print("This password is strong enough")
            strong_password = True
        else:
            print("Password is not strong enough")


generate_password()
 



    
