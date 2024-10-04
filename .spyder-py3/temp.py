# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

WORDLIST_FILENAME = "words.txt"


def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    return wordlist



def match_with_gaps(my_word, other_word):
    '''
    my_word: string with _ characters, current guess of secret word
    other_word: string, regular English word
    returns: boolean, True if all the actual letters of my_word match the 
        corresponding letters of other_word, or the letter is the special symbol
        _ , and my_word and other_word are of the same length;
        False otherwise: 
    '''
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    my_word_stripped = "".join(my_word.split())
    if len(my_word_stripped) == len(other_word):
        for count, char in enumerate(my_word_stripped):
            if char == "_":
                if other_word[count] in my_word_stripped:
                    return False
            elif char != other_word[count]:
                return False 
        return True
    else:
        return False


print(match_with_gaps("te_ t", "tact"))
print(match_with_gaps("a_ _ le", "banana")) 
print(match_with_gaps("a_ _ le", "apple")) 
print(match_with_gaps("a_ ple", "apple")) 

def show_possible_matches(my_word):
    '''
    my_word: string with _ characters, current guess of secret word
    returns: nothing, but should print out every word in wordlist that matches my_word
             Keep in mind that in hangman when a letter is guessed, all the positions
             at which that letter occurs in the secret word are revealed.
             Therefore, the hidden letter(_ ) cannot be one of the letters in the word
             that has already been revealed.

    '''
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    all_possible_matches=list()
    my_word_stripped = "".join(my_word.split())
    for word in wordlist:
        match = match_with_gaps(my_word_stripped,word)
        if match == True:
            all_possible_matches.append(word)
    print(all_possible_matches)
              
