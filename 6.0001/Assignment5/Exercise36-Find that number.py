# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 20:15:30 2022

@author: staaf
"""

import random 

number_under_onehundred = random.randint(1,99)
print(number_under_onehundred)
total_sum = 0
while total_sum <= number_under_onehundred:
    user_input = input("Enter yes to add a new number: ")
    
    if user_input == "yes":
        new_number = random.randint(1,99)
        print("New number is", new_number)
        total_sum += new_number  
        print("Total sum is ", total_sum)
     