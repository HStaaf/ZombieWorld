# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 12:02:22 2022

@author: staaf
"""

import random
xMin=1
xMax=2
average = (xMin+xMax)/2
error = abs(0-eval('average**4-7'))

count = 0
while abs(error) > 0.001:
    if error < 0:
        xMax = average
    elif error > 0:
        xMin = average
    average = (xMin+xMax)/2
    error = 0-eval('average**4-7')
    count +=1

solution = round(average,3)
print(count)
print(solution)
    
