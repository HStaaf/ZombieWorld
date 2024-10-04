# -*- coding: utf-8 -*-
"""
Created on Wed Jul  6 19:04:14 2022

@author: staaf
"""
import numpy 


x = int(input("Enter number x: "))
y = int(input("Enter number y: "))

resultpow = x**y
resultlog = int(numpy.log2(x))

print(f"x**y = {resultpow}")
print(f"log(x) = {resultlog}")
