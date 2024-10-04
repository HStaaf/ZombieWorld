# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 10:44:49 2022

@author: staaf
"""

def create_multiplikation_table():
    userinput = int(input("Please enter grid: "))
    list_str = [n for n in range(1,userinput+1)]
    new_string = ""

    counter = 1
    while counter <= userinput:
        new_string = ""
        for integer in list_str:
            number = integer*counter
            string = str(number)
            if len(string)==1:
                formatted_string = string.rjust(len(string)+3)
                new_string =  new_string + formatted_string
            elif len(string) == 2:
                formatted_string = string.rjust(len(string)+2)
                new_string = new_string + formatted_string
            elif len(string) == 3:
                formatted_string = string.rjust(len(string)+1)
                new_string = new_string + formatted_string
            elif len(string) == 4:
                formatted_string = string.rjust(len(string)+0)
                new_string = new_string + formatted_string    
        counter +=1
        print(new_string)

create_multiplikation_table()
