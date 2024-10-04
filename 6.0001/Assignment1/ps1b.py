# -*- coding: utf-8 -*-
"""
Created on Wed Jul  6 19:04:14 2022

@author: staaf
"""
annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi­annual raise, as a decimal: "))

portion_down_payment = total_cost*0.25
current_savings = 0
r = 0.04
months = 0

while portion_down_payment > current_savings:
    if months > 0 and months % 6 == 0:
        annual_salary = annual_salary*(1+semi_annual_raise) 
    current_savings += current_savings*r/12
    current_savings += annual_salary/12*portion_saved
    months += 1

print(f"Number of months {months}")

    
 
