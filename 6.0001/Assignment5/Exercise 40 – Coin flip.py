# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 20:32:45 2022

@author: staaf
"""

import random

resulting_list = []
four_consecutive_times = False

flips = 0
while not four_consecutive_times:
    random_generator = random.randint(1, 2)
    coin_side = "T" if random_generator == 1 else "H"
    resulting_list.append(coin_side)
    
    flips += 1

    if len(resulting_list) >= 4:
        last_four = resulting_list[-4:]
        if "T" not in last_four or "H" not in last_four:
            four_consecutive_times = True

print(flips)          
print(resulting_list)        
    