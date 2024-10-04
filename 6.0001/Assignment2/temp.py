VOWELS = 'aeiou'
CONSONANTS = 'bcdfghjklmnpqrstvwxyz'
HAND_SIZE = 7
SCRABBLE_LETTER_VALUES = {
    'a': 1, 'b': 3, 'c': 3, 'd': 2, 'e': 1, 'f': 4, 'g': 2, 'h': 4, 'i': 1, 'j': 8, 'k': 5, 'l': 1, 'm': 3, 'n': 1, 'o': 1, 'p': 3, 'q': 10, 'r': 1, 's': 1, 't': 1, 'u': 1, 'v': 4, 'w': 4, 'x': 8, 'y': 4, 'z': 10
}
#WORDLIST_FILENAME = "words.txt"



def calculate_handlen(hand):

    length = 0
    for key in hand:
        length += hand.get(key)
    return length  

def is_valid_word(word, hand, word_list):

    test_hand = hand.copy()
    lowerCaseWord = word.lower()
    for i in word_list:
        i = i.lower()
    
    if "*" in lowerCaseWord:
        list_of_possible_wc_words = list()
        list_of_wc_words = list()
        for vowel in VOWELS:
            possible_word = lowerCaseWord.replace("*",vowel)
            list_of_possible_wc_words.append(possible_word)
        for wcw in list_of_possible_wc_words:
            if wcw in word_list:
                list_of_wc_words.append(wcw)
        if not list_of_wc_words:
            return False
        else:
            for letter in lowerCaseWord:
                if letter in test_hand and test_hand[letter]>0:
                    test_hand[letter] -=1
                else:
                    return False
            return True
    elif lowerCaseWord in word_list:
        for letter in lowerCaseWord:
            if letter in test_hand and test_hand[letter]>0:
                test_hand[letter] -=1
            else:
                return False
        return True
    
def display_hand(hand):

    handlist =list()
    for letter in hand.keys():
        for j in range(hand[letter]):
             handlist.append(letter)
    return " ".join(handlist)

def get_word_score(word, n):

    lowerCaseString = word.lower()
    first_component_value = 0
    second_component_value = 0
    for letter in lowerCaseString:
        if letter == "*":
            first_component_value += 0
        else:
            first_component_value+= SCRABBLE_LETTER_VALUES[letter]
    value_check_second_component = 7*len(lowerCaseString)-3*(n-len(lowerCaseString))
    if value_check_second_component > 1:
        second_component_value += value_check_second_component
    else:
        second_component_value += 1
    word_score =  first_component_value*second_component_value
    return word_score

def update_hand(hand, word):
    new_hand = hand.copy()
    lowerCaseString = word.lower()
    for letter in lowerCaseString:
        if letter in new_hand and new_hand[letter]>0:
            new_hand[letter] -=1
    return new_hand

def play_hand(current_hand):
    # Keep track of the total score
    hand_score = 0
    # As long as there are still letters left in the hand:
    
    while calculate_handlen(current_hand) > 0:
        current_hand_length = calculate_handlen(current_hand)
        # Display the hand
        print("Current Hand: " + display_hand(current_hand))
        # Ask user for input
        entered_word = input("Enter word or !! to indicate that your are finished: ")        
        # If the input is two exclamation points: ""
        if entered_word == "!!":
            # End the game (break out of the loop)
            break            
        # Otherwise (the input is not two exclamation points):
        else:
            # If the word is valid:
            if is_valid_word(entered_word, current_hand,word_list) == True:
                scored_points = get_word_score(entered_word, current_hand_length)
                print(scored_points)
                hand_score += scored_points    
                # Tell the user how many points the word earned,
                # and the updated total score
                print(f"'{entered_word}' earned {scored_points} points. Total: {hand_score}\n")    
                # Otherwise (the word is not valid):
                # Reject invalid word (print a message)
            else:
                print("That is not a valid word. Please choose another word. \n")
        # update the user's hand by removing the letters of their inputted word
        current_hand = update_hand(current_hand, entered_word)   
    # Game is over (user entered '!!' or ran out of letters),
    # so tell user the total score
    # Return the total score as result of function
    if entered_word == "!!":
        print(f"Total score for this hand: {hand_score} points \n----------")
        return hand_score
    else:
        print(f"Ran out of letters \n Total score for this hand: {hand_score} points \n----------")
        return hand_score
    
hand = {'*':1, 'u':1, 'e':2, 't':1, 'c':1, 'p':1, 'f':1}
word_list = ["pot","cue","pet"]         

play_hand(hand)