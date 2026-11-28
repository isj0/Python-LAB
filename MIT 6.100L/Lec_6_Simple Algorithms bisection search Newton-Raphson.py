# -*- coding: utf-8 -*-
"""
Created on Mon Nov  9 22:54:23 2026

@author: Sunny
"""

# Example -  Fast square root


# x = 0.5
# epsilon = 0.01
# if x >= 1:
#     low = 1.0
#     high = x
# else:
#     low = x
#     high = 1.0
    
# num_guesses = 0
# guess = (high + low) / 2.0

# while abs(guess**2 - x) >= epsilon:
#     print(f"low = {low}, high = {high}, and guess = {guess}")
#     if guess**2 < x:
#         low = guess
#     else:
#         high = guess
#     guess = (high + low) / 2.0
#     num_guesses += 1
    
# print(f"num_guesses = {num_guesses}")
# print(f"{guess} is close to square root of", x)

# Example - Find the cube root using bisection search

# cube = 125
# epsilon = 0.01
# low = 0
# high = cube

# guess = (high + low) / 2

# while abs(guess**3 - cube) > epsilon:
#     if guess**3 > cube:
#         high = guess
#     else:
#         low = guess
        
#     guess = (high + low) / 2
    
# print(guess)
        

# if cube >= 0:
#     low = 0
#     high = cube
# else:
#     low = cube
#     high = 1.0
    
# num_guesses = 0
# guess = (high + low) / 2.0

# while (abs(guess**3 - cube)) >= epsilon:
#     if guess**3 < cube:
#         low = guess
#     else:
#         high = guess
    
#     num_guesses += 1
#     guess = (high + low) / 2.0


# print(f"num_guesses = {num_guesses}")
# print(f"{guess} is close to cube root of", cube)

# Example - Newton Raphson algorithm

# epsilon = 0.01
# k =  24.0
# guess = k / 2.0
# num_guesses = 0


# while abs(guess**2 - k) >= epsilon:
#     num_guesses += 1
#     guess = guess - (((guess**2) - k) / (2*guess))
    
# print(f"Number of guesses: {num_guesses}")
# print(f"Square root of {k} is about {guess}")

# Finger Exercise - guess the number

N = 999
low = 0
high = 1001
guess = (high + low) // 2
count = 0

while guess != N:
    print(guess)
    if guess > N:
        high = guess
    else:
        low = guess
    
    guess = (high + low) // 2
    count += 1
    
print(f"Number of guesses: {count}.")
print(f"Answer: {guess}")


















