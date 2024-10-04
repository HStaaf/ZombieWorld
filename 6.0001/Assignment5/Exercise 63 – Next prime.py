# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 21:32:33 2022

@author: staaf
"""

from itertools import count
import math

def is_prime(number):
    if number == 1 or number == 2:
        return True
    else:
        i = 2
        sqrt_of_number = int(math.sqrt(number))
        while i <= sqrt_of_number:
            if number % i == 0:
                return False
            elif i == sqrt_of_number:
                return True
            i +=1


def next_prime(userinput):
    for i in count(start = 1):
        next_number = userinput + i
        while not is_prime(next_number):
            next_number +=1
        return next_number
            

        
print(next_prime(24))

# print(stored_number)    


