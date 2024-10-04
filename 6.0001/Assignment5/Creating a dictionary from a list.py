# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 19:56:18 2022

@author: staaf
"""


my_list = ["Henrik","Anna","Henrik","Tolia","Henrik","Anna","Fredrik","Ola","Henrik"]
my_dict= {}

for item in my_list:
    if item not in my_dict: 
        my_dict[item] = 1
    else:
        my_dict[item] +=1

    
print(my_dict)