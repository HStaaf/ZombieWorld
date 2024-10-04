# -*- coding: utf-8 -*-
"""
Created on Sat Aug 20 10:48:18 2022

@author: staaf
"""
import string
import re

phrase = "PURPLE COW"
text = "Did you see a purple !!    cows  around     !!!!!?2"
text = 'PURPLE COW'
text = 'The purple cow is soft and cuddly.'
text = 'The farmer owns a really PURPLE cow.'
text = 'Purple!!! Cow!!!'
text = 'purple@#$%cow     2'
text = 'Did you see a  purple          cow?'
text = 'Purple cow are cool!'
#text = 'The purple blob over there is a cow.'
#text = 'How now brown cow.'
#text = 'Cow!!! Purple!!!'
#text = 'purplecowpurplecowpurplecow'
#Taking care of punctuation and extra spaces

phrase = str.lower(phrase)      
  
punctuation_stripped = ""
for char in text:
     if char in string.punctuation:
         punctuation_stripped += " "
     else:    
         punctuation_stripped += char.lower()
punctuation_no_spaces = re.sub(' +', ' ',punctuation_stripped)
print(text)
print(punctuation_no_spaces)
if phrase in punctuation_no_spaces:
    print("True")
else:
    print("False")


