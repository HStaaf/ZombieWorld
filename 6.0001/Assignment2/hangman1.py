# Problem Set 2, hangman.py
# Name: 
# Collaborators:
# Time spent:

# Hangman Game
# -----------------------------------
# Helper code
# You don't need to understand this helper code,
# but you will have to know how to use the functions
# (so be sure to read the docstrings!)
import random
import string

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



def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)
    
    Returns a word from wordlist at random
    """
    return random.choice(wordlist)

# end of helper code

# -----------------------------------

# Load the list of words into the variable wordlist
# so that it can be accessed from anywhere in the program
wordlist = load_words()


def is_word_guessed(secret_word, letters_guessed):
    '''
    secret_word: string, the word the user is guessing; assumes all letters are
      lowercase
    letters_guessed: list (of letters), which letters have been guessed so far;
      assumes that all letters are lowercase
    returns: boolean, True if all the letters of secret_word are in letters_guessed;
      False otherwise
    '''
    guess = str()
    for char in secret_word:
        for letter in letters_guessed:
            if char == letter:
                guess +=char
    if guess == secret_word:
        return True
    else:
        return False
        


def get_guessed_word(secret_word, letters_guessed):
    '''
    secret_word: string, the word the user is guessing
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string, comprised of letters, underscores (_), and spaces that represents
      which letters in secret_word have been guessed so far.
    '''
    showbox_list = list()
    for char in secret_word:
        showbox_list.append("_ ")
    
    for letter in letters_guessed:
        for count, char in enumerate(secret_word):
            if letter == char:
                showbox_list[count] = letter
            else:
                continue
            
    showbox_str = ''.join(showbox_list)
    
    return showbox_str    
  

def get_available_letters(letters_guessed):
    '''
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string (of letters), comprised of letters that represents which letters have not
      yet been guessed.
    '''
    all_available_letters = string.ascii_lowercase
    remaining_available_letters = str()
    for char in all_available_letters:
        if char not in letters_guessed:
            remaining_available_letters += char
        else:
            continue
    return remaining_available_letters
    

def hangman(secret_word):
    '''
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses

    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a letter!
    
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
    
    Follows the other limitations detailed in the problem write-up.
    '''
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    secret_word = choose_word(wordlist)
    guesses = 10
    remaining_available_letters = string.ascii_lowercase
    letters_guessed = list()
    warnings = 3
    vowel = "aeiou"
    print(remaining_available_letters)
    print("Welcome to the game Hangman!\nI am thinking of a word that is %d letters long" %len(secret_word))
    
    while not is_word_guessed(secret_word,letters_guessed) and guesses > 0:
        my_little_letters = get_available_letters(letters_guessed)
        print("---------------------")
        print(f"You have {warnings} warnings left")
        print(f"You have {guesses} guesses left")
        print(f"Available letters: {my_little_letters}")
        letter = str.lower(input("Please guess a letter: "))        
            
        if letter.isalpha() == False:
            if warnings > 0:
                warnings -=1
                print("This is not a valid letter. You get a warning.")
            if warnings == 0:
                guesses -=1
                print("You continue picking other things than letters. You have no warnings left and have now lost a guess instead.")
        elif letter in letters_guessed:
            if warnings > 0:
                warnings -=1
                print("You have already picked this, you will get a warning.")
            if warnings == 0:
                guesses -=1
                print("You continue picking letters already picked. You have no warnings left and have now lost a guess instead.")
        else:
            if letter not in secret_word and letter in vowel:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Oops! That letter is not in my word: {incomplete_secret_word}. It is also a vowel so you will lose 2 guesses")
                guesses -=2
            elif letter not in secret_word:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Oops! That letter is not in my word: {incomplete_secret_word}")
                guesses -=1
            elif letter in secret_word:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Good guess: {incomplete_secret_word}")
    if is_word_guessed(secret_word,letters_guessed) == True:
        print("You have won the game")
    else:
        print("You have lost the game")
        print(f"The word was {secret_word}")
                   
    

# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the first two lines to test
#(hint: you might want to pick your own
# secret_word while you're doing your own testing)


# -----------------------------------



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
    if not all_possible_matches:
        print("No matches found")
    else:
        convert_to_string = str()
        for i in all_possible_matches:
            convert_to_string += i + " "
        print(convert_to_string)
        



def hangman_with_hints(secret_word):
    '''
    secret_word: string, the secret word to guess.
    
    Starts up an interactive game of Hangman.
    
    * At the start of the game, let the user know how many 
      letters the secret_word contains and how many guesses s/he starts with.
      
    * The user should start with 6 guesses
    
    * Before each round, you should display to the user how many guesses
      s/he has left and the letters that the user has not yet guessed.
    
    * Ask the user to supply one guess per round. Make sure to check that the user guesses a letter
      
    * The user should receive feedback immediately after each guess 
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the 
      partially guessed word so far.
      
    * If the guess is the symbol *, print out all words in wordlist that
      matches the current guessed word. 
    
    Follows the other limitations detailed in the problem write-up.
    '''
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    secret_word = choose_word(wordlist)
    guesses = 10
    remaining_available_letters = string.ascii_lowercase
    letters_guessed = list()
    warnings = 3
    vowel = "aeiou"
    print(remaining_available_letters)
    print("Welcome to the game Hangman!\nI am thinking of a word that is %d letters long" %len(secret_word))
    
    while not is_word_guessed(secret_word,letters_guessed) and guesses > 0:
        my_little_letters = get_available_letters(letters_guessed)
        print("---------------------")
        print(f"You have {warnings} warnings left")
        print(f"You have {guesses} guesses left")
        print(f"Available letters: {my_little_letters}")
        letter = str.lower(input("Please guess a letter: "))        
        

        if letter.isalpha() == False and letter !="*":
            if warnings > 0:
                warnings -=1
                print("This is not a valid letter. You get a warning.")
            if warnings == 0:
                guesses -=1
                print("You continue picking other things than letters. You have no warnings left and have now lost a guess instead.")
        elif letter == "*":
            incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
            show_possible_matches(incomplete_secret_word)
        elif letter in letters_guessed:
            if warnings > 0:
                warnings -=1
                print("You have already picked this, you will get a warning.")
            if warnings == 0:
                guesses -=1
                print("You continue picking letters already picked. You have no warnings left and have now lost a guess instead.")
        else:
            if letter not in secret_word and letter in vowel:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Oops! That letter is not in my word: {incomplete_secret_word}. It is also a vowel so you will lose 2 guesses")
                guesses -=2
            elif letter not in secret_word:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Oops! That letter is not in my word: {incomplete_secret_word}")
                guesses -=1
            elif letter in secret_word:
                letters_guessed.append(letter)
                incomplete_secret_word = get_guessed_word(secret_word,letters_guessed)
                print(f"Good guess: {incomplete_secret_word}")
    if is_word_guessed(secret_word,letters_guessed) == True:
        print("You have won the game")
    else:
        print("You have lost the game")
        print(f"The word was {secret_word}")



# When you've completed your hangman_with_hint function, comment the two similar
# lines above that were used to run the hangman function, and then uncomment
# these two lines and run this file to test!
# Hint: You might want to pick your own secret_word while you're testing.


if __name__ == "__main__":
    # pass

    # To test part 2, comment out the pass line above and
    # uncomment the following two lines.
    
    #secret_word = choose_word(wordlist)
    #hangman(secret_word)

###############
    
    # To test part 3 re-comment out the above lines and 
    # uncomment the following two lines. 
    
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word)
