# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 21:32:33 2022

@author: staaf
"""

from sympy.solvers import solve
from sympy import Symbol
import math


def is_prime(number):
    if number == 2 or number == 3:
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

def perfect_number_finder(number):
    x = Symbol('x')
    solution = solve(2**(x - 1)*(2**x-1)-number,x) 

    real_solution =0
    for i in range(len(solution)):
        try: 
            real_solution += int(solution[i])
        except:
            continue
           
    perfect_number_list = []
    for i in range(real_solution+1):
        if is_prime(2**i-1):
            calculation = 2**(i - 1)*(2**i-1)
            perfect_number_list.append(calculation)
    return print("Number of perfect numners:",len(perfect_number_list),", List of numbers:",perfect_number_list)    
        
perfect_number_finder(100000000000000000000000000)

    
