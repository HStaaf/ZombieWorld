# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 19:56:18 2022

@author: staaf
"""

# initialize the Python lists  
lt1 = [2, 1, 5, 9, 19, 39]  
lt2 = [2, 4, 6, 8, 10, 12]  
lt3 = [i for item in zip(lt1, lt2) for i in item]  

    
print(lt3)

