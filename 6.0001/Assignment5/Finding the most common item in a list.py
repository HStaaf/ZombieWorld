# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 19:56:18 2022

@author: staaf
"""


my_list = ["Anna","Henrik","Tolia","Henrik","Anna","Fredrik","Ola","Anna","Henrik"]

most_common = max(my_list,key=my_list.count)
    
print(most_common)