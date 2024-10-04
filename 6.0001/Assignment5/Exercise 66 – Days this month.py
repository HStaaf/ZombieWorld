# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 21:32:33 2022

@author: staaf
"""

def online_shipping(ordered_items):
    shipping_cost = 0
    for i in range(ordered_items):
        if i == 0:
            shipping_cost += 3.10
        else:
            shipping_cost += 0.95

    s = "{:,.2f}".format(shipping_cost)        
    return print(f"Total shipping cost is ${s}")       
        
online_shipping(132)



