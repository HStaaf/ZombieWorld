# -*- coding: utf-8 -*-
"""
Created on Mon Aug 22 18:44:09 2022

@author: staaf
"""



def is_palindrome(user_input):
    string_to_list = list(user_input.lower())

    i = 0
    k = 1

    if len(string_to_list) % 2 == 0:
        while i < len(string_to_list)/2:
            if string_to_list[i] == string_to_list[-k]:
                if i == len(string_to_list)/2-1:
                    print(user_input, "is a palindrome")
                    break
                else:
                    i += 1
                    k += 1
                    continue
            else:
                print(user_input, "is not a palindrome")
                break
    else:
        while i < len(string_to_list)//2:
            if string_to_list[i] == string_to_list[-k]:
                if i == len(string_to_list)//2-1:
                    print(user_input, "is a palindrome")
                    break
                else:
                    i += 1
                    k += 1
                    continue
            else:
                print(user_input, "is not a palindrome")
                break        

        
is_palindrome("Sit on a potato pan Otis")