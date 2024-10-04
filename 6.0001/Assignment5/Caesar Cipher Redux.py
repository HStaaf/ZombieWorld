# -*- coding: utf-8 -*-
"""
Created on Sun Aug 21 20:20:56 2022

@author: staaf
"""

import string


def slow_shift_n(letter, amount):
    table = string.ascii_lowercase[amount:] + string.ascii_lowercase[:amount]
    try:
        index = string.ascii_lowercase.index(letter)
        return table[index]
    except ValueError:
        return letter

def slow_caesar(message, amount):
    amount = amount % 26
    print(amount)
    enc_list = [slow_shift_n(letter, amount) for letter in message]
    return "".join(enc_list)

print(slow_caesar("hi there how are you", 10))
