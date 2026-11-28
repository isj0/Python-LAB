# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 23:42:27 2026

@author: Sunny
"""

# Example 1 - Break and continue

# even = 0

# for i in range(5, 6):
#     if i % 2 == 0:
#         even += 1
    
# print(even)

# Example 2 - Strings and Loops

# s = "demo loops - fruit loops"
# for index in range(len(s)):
#     if s[index] == 'i' or s[index] == 'u':
#         print("There is an i or u")
        
# for char in s:
#     if char == 'i' or char == 'u':
#         print("There is an i or u")
        
# for char in s:
#     if char in 'iu':
#         print("There is an i or u")

# Example 3 - Robot Cheerleaders

# an_letters = "aefhilmnorsxAEFHILMNORSX"

# word = input("I will for you! Enter a word: ")
# times = int(input("Enthusiasm level (1-10): "))

# for c in word:
#     if c in an_letters:
#         print(f"Give me an {c}: {c}")
#     else:
#         print(f"Give a {c}: {c}")

# print("What's that spell?")
# for i in range(times):
#     print(word, "!!!")

# Example 4 - Unique letters

# s = "abcabcdabcde"
# seen = ""
# for c in s:
#     if c not in seen:
#         seen += c
        
# print(seen)
# print("unique letter", len(seen))


# Guess and Check - Square root
# guess = 0
# neg_flag = False
# x = int(input("enter an integer: "))

# if x < 0:
#     neg_flag = True
    
# while guess**2 < x:
#     guess += 1
    
# if guess**2 == x:
#     print("Square root of", x, "is", guess)
# else:
#     print(x, "is not a perfect square")
#     if neg_flag:
#         print("Just checking... did you mean", -x, "?")


# Secret Number
# secret = 4
# found = False

# for i in range(1, 11):
#     if i == secret:
#         found = True
        
# if not found:
#     print("Not found")
# else:
#     print("Found")
        


# Guess-and-Check Cube Root: Positive cubes

# cube = int(input("Enter an integer: "))

# for guess in range(abs(cube+1)):
#     if guess**3 >=  abs(cube):
#         break
    
# if guess**3 != abs(cube):
#     print(cube, "is not a perfect cube.")
# else:
#     if cube < 0:
#         guess = -guess
#     print("Cube root of", str(cube), "is", str(guess))


# Guess-and-check word problems
# for alyssa in range(11):
#     for ben in range(11):
#         for cindy in range(11):
#             total = (alyssa + ben + cindy == 10)
#             two_less = (ben == alyssa-2)
#             twice = (cindy == 2*alyssa)
#             if total and two_less and twice:
#                 print(f"Alyssa sold {alyssa} tickets")
#                 print(f"Ben sold {ben} tickets")
#                 print(f"Cindy sold {cindy} tickets")


# Improved Guess-and-check word problems

# for alyssa in range(1001):
#     ben = max(alyssa - 20, 0)
#     cindy = alyssa * 2
#     if ben + ben + alyssa == 1000:
#         print(f"Alyssa sold {alyssa} tickets")
#         print(f"Ben sold {ben} tickets")
#         print(f"Cindy sold {cindy} tickets")


# Floating point error

# x = 0
# for i in range(10):
#     x += 0.1
# print(x == 1)
# print(x, "is the same as?", 10*0.1)


# Decimal to Binary
# num = 12
# result = ''
# if num == 0:
#     result = '0'
# while num > 0:
#     result = str(num%2) + result
#     num = num // 2
    
# print(result)

# Decimal to Binary - handle negative numbers

# num = int(input("Enter a number: "))
# if num < 0:
#     is_neg = True
# else:
#     is_neg = False

# result = ''
# if num == 0:
#     result = '0'
# while num > 0:
#     result = str(num%2) + result
#     num = num // 2

# if is_neg:
#     result = '-' + result
    
# print(result)

# Finger Exercise - Find Cube root

N = int(input("Enter a number: "))

guess = 0

while guess**3 < N:
    guess += 1
    
if guess**3 == N:
    print(f"{N} is a perfect cube and its cube root is {guess}.")
else:
    print(f"{N} is not a perfect cube.")
    
# Cube root using for loop
for i in range(N+1):
    if i**3 >= N:
        break
    
if i**3 == N:
    print(f"Cube root found and its {i}..")
else:
    print(f"Not found, and {N} is not a perfect cube..")



















