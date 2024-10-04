# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 20:17:20 2022

@author: staaf
"""
import string 

string_one = "tom marvolo riddle"
string_two = "i am lord voldemort"

#Removing any spaces in the original strings
string_one_stripped = list(string_one.replace(" ", ""))
string_two_stripped = list(string_two.replace(" ", "")) 

#Creating my hash tables for the two strings
hash_table_one = [0] * len(string.ascii_lowercase)
hash_table_two = hash_table_one[:]

#Updating hash table one for string one
for i in string_one_stripped:
    index_num = ord(i)-ord("a")
    hash_table_one[index_num] +=1

#Updating hash table two for string two
for i in string_two_stripped:
    index_num = ord(i)-ord("a")
    hash_table_two[index_num] +=1

#Testing if the two hash tables are identical
if hash_table_one == hash_table_two:
    print("Is an anagram")
else:
    print("Not an anagram")

    
# letters = [i for i in string.ascii_lowercase]
# numbers = [i for i in range(len(string.ascii_lowercase))]
# dic_lett_nums = dict(zip(letters,numbers))