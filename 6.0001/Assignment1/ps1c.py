# -*- coding: utf-8 -*-
"""
Created on Wed Jul  6 19:04:14 2022

@author: staaf
"""

annual_salary= int(input("Enter your starting salary: "))
total_cost_house = 1000000
portion_down_payment = 0.25*total_cost_house
current_savings = 0
ord_annual_salary = annual_salary 
semi_annual_raise = 0.07
r = 0.04

#Testing if the total salary when saving 100% is greater than the down payment of the house after 36 months
for month in range(1,37):
    if month > 6 and month % 6 == 1:
        annual_salary = annual_salary*(1+semi_annual_raise)
    current_savings = current_savings + current_savings*r/12 + annual_salary/12*1

#If you do not have enough money after 36 months to buy the house you will have to make adjustments to your job or your plans to buy a house    
if current_savings < portion_down_payment:
    print("Get a new job or buy a cheaper hours")
else: #We enter the else part of the if statement if your total income surpasses the down payment
    a=0 # Defining the floor for the bisection calculations 
    z=10000 # Defining the ceiling for the bisection calculations
    steps = 0 # initializing the number of steps in searching the required interest rate
    while True:
        steps = steps +1
        guess=(a+z)/2 # Making an initial guess to the required savings rate.
        current_savings = 0 # resetting the current savings
        annual_salary = ord_annual_salary # resetting the annual salary
        for month in range(1,37):
            if month > 6 and month % 6 == 1:
                annual_salary = annual_salary*(1+semi_annual_raise)
            current_savings = current_savings + current_savings*r/12 + annual_salary/12*guess/10000
        my_savings = current_savings
        if my_savings - portion_down_payment> 50: #Resetting the value of z to the average of a and z if my savings is at least 50 dollars greater than the required down payment
            z = guess
        elif my_savings -portion_down_payment<-50: #Resetting the value of a to the average of a and z if my savings is at least 50 dollars less than the required down payment
            a = guess
        else:
            guess = guess/10000
            print(f"Best savings rate: {guess}")
            print(f"Steps in bisection search: {steps}")
            break
    
            
        
           
        

    
