# Problem Set 2, hangman.py
# Name:
# Collaborators:
# Time spent:

import random
import string

# -----------------------------------
# HELPER CODE
# -----------------------------------

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    returns: list, a list of valid words. Words are strings of lowercase letters.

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
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    """
    wordlist (list): list of words (strings)

    returns: a word from wordlist at random
    """
    return random.choice(wordlist)

# -----------------------------------
# END OF HELPER CODE
# -----------------------------------


# Load the list of words to be accessed from anywhere in the program
wordlist = load_words()

def has_player_won(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: boolean, True if all the letters of secret_word are in letters_guessed,
        False otherwise
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    ans = True
    
    for ch in secret_word:
        if ch not in letters_guessed:
            ans = False
            
    return ans


def get_word_progress(secret_word, letters_guessed):
    """
    secret_word: string, the lowercase word the user is guessing
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters and asterisks (*) that represents
        which letters in secret_word have not been guessed so far
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    ans = ""
    
    for ch in secret_word:
        if ch not in letters_guessed:
            ans += '*'
        else:
            ans += ch
            
    return ans


def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of lowercase letters), the letters that have been
        guessed so far

    returns: string, comprised of letters that represents which
      letters have not yet been guessed. The letters should be returned in
      alphabetical order
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    all = string.ascii_lowercase
    ans = ""
    
    for ch in all:
        if ch not in letters_guessed:
            ans += ch

    return ans

def get_help(secret_word, letters_available):
    
    """
    secret_word: string, the lowercase word the user is guessing
    letters_available: string, of letters that have not been guessed yet.

    returns: random letter from the secret word, to be revealed to the 
    user upon entering '!'
    """
    
    letters = get_available_letters(letters_available)
    
    choose_from = ""
    
    for ch in letters:
        if ch in secret_word:
            choose_from += ch
    
    new = random.randint(0, len(choose_from)-1)
    revealed_letter = choose_from[new]
    
    return revealed_letter



def hangman(secret_word, with_help):
    """
    secret_word: string, the secret word to guess.
    with_help: boolean, this enables help functionality if true.

    Starts up an interactive game of Hangman.

    * At the start of the game, let the user know how many
      letters the secret_word contains and how many guesses they start with.

    * The user should start with 10 guesses.

    * Before each round, you should display to the user how many guesses
      they have left and the letters that the user has not yet guessed.

    * Ask the user to supply one guess per round. Remember to make
      sure that the user puts in a single letter (or help character '!'
      for with_help functionality)

    * If the user inputs an incorrect consonant, then the user loses ONE guess,
      while if the user inputs an incorrect vowel (a, e, i, o, u),
      then the user loses TWO guesses.

    * The user should receive feedback immediately after each guess
      about whether their guess appears in the computer's word.

    * After each guess, you should display to the user the
      partially guessed word so far.

    -----------------------------------
    with_help functionality
    -----------------------------------
    * If the guess is the symbol !, you should reveal to the user one of the
      letters missing from the word at the cost of 3 guesses. If the user does
      not have 3 guesses remaining, print a warning message. Otherwise, add
      this letter to their guessed word and continue playing normally.

    Follows the other limitations detailed in the problem write-up.
    """
    # FILL IN YOUR CODE HERE AND DELETE "pass"
    
    
    secret_word_length = len(secret_word)
    num_guesses = 10
    
    print('Welcome to Hangman!')
    print(f"I am thinking of a word that is {secret_word_length} letters long.")
    print("-------------")
    
    letters = []
    vowels = ['a', 'e', 'i', 'o', 'u']
    unique = []
    
    while num_guesses > 0:
        
        print(f"You currently have {num_guesses} guesses left.")
        print("Available letters:", get_available_letters(letters))        
        letter = input("Please guess a Letter: ").lower()
        
        letters.append(letter)
        progress = get_word_progress(secret_word, unique)
        
        
        if letter.isalpha() or with_help:
            
            if letter in secret_word:
                if letter not in unique:
                    unique.append(letter)
                    progress = get_word_progress(secret_word, unique)
                    print("Good guess:", progress)
                    has_player_won(secret_word, unique)
                else:
                    print("Oops! You've already guessed that letter:", progress)
                    
            elif letter == "!" and num_guesses >= 3 and with_help:
            
                rev = get_help(secret_word, progress)
                unique.append(rev)
                letters.append(rev)
                progress = get_word_progress(secret_word, unique)
                print("Letter revealed:", rev)
                print(progress)
                num_guesses -= 3
                has_player_won(secret_word, unique)
                
            elif letter == "!" and num_guesses < 3:
            
                print("Oops! Not enough guesses left:", progress)
                
                    
                    
            elif letter not in secret_word:
                print("Oops! That letter is not in my word: ", progress)
                
                if letter in vowels:
                    num_guesses -= 2
                    
                else:
                    num_guesses -= 1
        
        else:
            print("Oops! That is not a valid letter. Please input a letter from the alphabet: ", progress)
    
        
        print("--------------")
        
        if has_player_won(secret_word, unique):
            print("Congratulations, you won!")
            total_score = (num_guesses + 4*len(unique)) + (3*len(secret_word))
            print(f"Your total score for this game is: {total_score}")
            break
        
        elif not has_player_won(secret_word, unique) and num_guesses == 0:
            print(f"Sorry, you ran out of guesses. The word was {secret_word}")
            break
        


# When you've completed your hangman function, scroll down to the bottom
# of the file and uncomment the lines to test

if __name__ == "__main__":
    # To test your game, uncomment the following three lines.

    secret_word = choose_word(wordlist)
    with_help = True
    hangman(secret_word, with_help)

    # After you complete with_help functionality, change with_help to True
    # and try entering "!" as a guess!

    ###############

    # SUBMISSION INSTRUCTIONS
    # -----------------------
    # It doesn't matter if the lines above are commented in or not
    # when you submit your pset. However, please run ps2_student_tester.py
    # one more time before submitting to make sure all the tests pass.
    
    
    
    
    # pass
