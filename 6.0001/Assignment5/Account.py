# -*- coding: utf-8 -*-
"""
Created on Thu Nov  3 17:31:11 2022

@author: staaf
"""

class Account:
    incrementer = 1000

    def __init__(self, balance):
        self.balance = balance        
        self.account_type = "deller snaebit account"
        Account.incrementer += 1
        self.account_number = Account.incrementer
    
    #Metod för att ta ut pengar om saldot är större än eller lika med uttagsbeloppet   
    def withdrawal(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False
        # print(f"Insufficient funds.\nYou can withdraw a maximum of ${self.balance}")

    #Metod för att sätta in pengar vilket ökar saldot med insättningsbeloppet    
    def deposit(self,amount):
        self.balance += amount
     
    def show_account_number(self):
        print(self.account_number)

    def show_account(self):
        return f"{self.account_number}:{self.account_type}:{self.balance}"    
  
    
  
    

