# -*- coding: utf-8 -*-
"""
Created on Sun Aug 21 11:52:54 2022

@author: staaf
"""

def add_it_up(n):
    try: 
        result = sum(range(n+1))
    except TypeError:
        result = 0
    return result

print(add_it_up(3.4))