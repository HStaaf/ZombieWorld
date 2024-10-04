# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 20:17:20 2022

@author: staaf
"""
import string 
import random
import itertools  

#Creating the sentence which we want to replicate and putting it into a list
sentence= "a computer science portal for geeks"
sentence_to_list = sentence.split(" ")

#Making the list of possible charachters to choose from
letters = string.ascii_lowercase
list_of_chars = [i for i in letters]
list_of_chars.append(" ")

def sentence_generator():
    new_string = ""
    for i in range(len(sentence)):
        new_string += list_of_chars[random.randint(0, len(list_of_chars)-1)]
        new_string_list = new_string.split(" ")
    return new_string_list


def comparingfunction(new_string_list):
    dict_compare = dict(itertools.zip_longest(sentence_to_list,new_string_list))
    score = 0
    for key, value in dict_compare.items():
        if key == value:
            score+=1
    current_string = " ".join(new_string_list)
    return score, current_string


def scoringfunction():
    high_score = 0
    counter = 0
    while high_score < len(sentence_to_list): 
        current_string = sentence_generator()
        current_score, stored_string = comparingfunction(current_string)
        if current_score > high_score:
            high_score = current_score
            print(f"New high score: {high_score}, for string: {stored_string}")
        counter += 1
        if counter % 1000000 == 0:
            print(high_score, stored_string)
        

scoringfunction()
