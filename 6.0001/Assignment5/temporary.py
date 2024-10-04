# -*- coding: utf-8 -*-
"""
Created on Mon Aug 29 20:42:02 2022

@author: staaf
"""
import itertools  

sentence= "a science computer portal for geeks"
sentenceTwo= "a computer science place for geeks"
sentence = sentence.split(" ")
sentenceTwo = sentenceTwo.split(" ")


def comparingfunction(new_string_list):
    dict_compare = dict(itertools.zip_longest(sentence,new_string_list))
    score = 0
    for key, value in dict_compare.items():
        if key == value:
            score+=1
    current_string = " ".join(new_string_list)
    return score, current_string

score, sentence = comparingfunction(sentenceTwo)  
print(score)
print(sentence)
