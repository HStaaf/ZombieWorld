# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 19:51:46 2022

@author: staaf
"""

def binary_to_decimal(user_input):
    
    binary_number = str(user_input)

    BinNumlist = list(binary_number)
    BinNumlist.reverse()

    sum = 0
    for i, num in enumerate(BinNumlist):
        sum += int(num)*2**i

    return print(sum)    

binary_to_decimal("101")