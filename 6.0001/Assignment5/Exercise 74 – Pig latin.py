# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 11:15:04 2022

@author: staaf
"""
import string

def pig_latin(sentence):
    vowels = 'aeiou'
    consonants = 'bcdfghjklmnpqrstvwxyz'
    consonants_upper = consonants.upper() 
    vowels_upper = vowels.upper() 

    all_consonsants = consonants + consonants_upper
    all_vowels = vowels + vowels_upper
    strToList = sentence.split()
            
    print(strToList)

    pig_latin_word = []
    if_vowel ="yay"
    if_consonant ="ay"
    for word in strToList:
        if word[0] in all_vowels:
            if word[-1] == ",":
                pig_latin_word.append(word[0:-1]+if_vowel+",")
            elif word[-1] == ".":
                pig_latin_word.append(word[0:-1]+if_vowel+".")
            else:
                pig_latin_word.append(word+if_vowel)
        elif word[0] in all_consonsants:
            if word[-1] == ",":
                pig_latin_word.append(word[1:-1]+word[0]+if_consonant + ",")
            elif word[-1] == ".":
                pig_latin_word.append(word[1:-1]+word[0]+if_consonant + ".")
            else:
                pig_latin_word.append(word[1:]+word[0]+if_consonant)                

    return " ".join(pig_latin_word)

print(pig_latin("Hello there, you all. What do you like to do during your freetime"))
        