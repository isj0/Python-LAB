# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import random
import string

word = "pant"
available = string.ascii_lowercase
L = []
length = len(word)
r = random.choice(word)

while length > 0:
    
    guess = input("Enter a letter: ")
    
    if guess in L:
        print("Copy")
        
    else:
        
        if guess.isalpha() or guess == '!':
            
            if guess in word:
                print("Good", length)
                L.append(guess)
            elif guess == '!':
                print("Letter revealed:", r)
                L.append(r)
                length -= 2
                print("length", length)
            else:
                
                length -= 1
                print("Wrong", length)
        else:
            print("Invalid")
            
    
        
print(L)


        

