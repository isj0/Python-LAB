# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 01:12:03 2026

@author: Sunny
"""

# Example 1
# question = input('Choose a verb: ')
# print('I can', question, 'better than you!')
# print((question+ ' ')*5, end='')

# Example 2 - Newton's Method for cube root
# x = int(input("What x to find the cube root of? "))
# g = int(input('What guess to start with? '))

# print('Current estimate cubed = ', g**3)
# next_g = g - ((g**3 - x)) / (3*g**2)
# print('Next guess to try = ', next_g)

# Example 3 - Comparison
# pset_time = 15
# sleep_time = 8
# print(sleep_time > pset_time)
# drive = True
# drink = False
# both = drink and drive
# print(both)

# Example 4 - Secret Number
# secret = 5
# guess = int(input('Enter your guess: '))
# if guess > secret:
#     print("Guess too high !")
# elif guess == secret:
#     print("Equal...")
# else:
#     print("Guess too low!")

# Example 5 - Branching example
# pset_time = int(input('Enter pset time: '))
# sleep_time = int(input('Enter sleep time: '))

# if (pset_time + sleep_time) > 24:
#     print("impossible!")
# elif (pset_time + sleep_time) >= 24:
#     print("full schedule")
# else:
#     leftover = abs(24-pset_time-sleep_time)
#     print(leftover, "h of free time!")
# print("End of day...")

# Finger Exercise
number = int(input('Enter a integer: '))

if number > 0:
    print('positive')
elif number < 0:
    print('negative')
else:
    print('zero')
























