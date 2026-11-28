# -*- coding: utf-8 -*-
"""
Created on Fri Nov  6 21:58:57 2026

@author: Sunny
"""

# Example 1 - Decimal to Binary

# num = int(input("enter a number: "))

# if num < 0:
#     is_neg = True
#     num = abs(num)
# else:
#     is_neg = False
    
# result = ''
# if num == 0:
#     result = '0'
    
# while num > 0:
#     result = str(num % 2) + result
#     num = num // 2
    
# if is_neg:
#     result = '-' + result
    
# print(result)

# Example 2 - Decimal fractions to Binary

# x = 0.625
# p = 0

# while ((2**p)*x) %1 != 0:
#     print("Remainder = ", str((2**p) * x - int((2**p) * x)))
#     p += 1
    
# num = int(x*(2**p))

# result = ''
# if num == 0:
#     result = '0'

# while num > 0:
#     result = str(num%2) + result
#     num = num//2
    
# for i in range(p - len(result)):
#     result = '0' + result
    
# result = result[0:-p] + '.' + result[-p:]

# print("The binary representation of the decimal " + str(x) + ' is ' + str(result))

# Example - Approximation algorithm

# x = 12345
# epsilon = 0.01
# num_guess = 0
# guess = 0
# increment = 0.0001

# while abs(guess**2 - x) >= epsilon and guess**2 <= x:
#     guess += increment
#     num_guess += 1
#     if num_guess % 100000 == 0:
#         print('Current guess = ', guess)
#         print("Current guess**2 - x = ", abs(guess**2 - x))
#     if num_guess % 1000000 == 0:
#         input('Continue??')
    
# print("num_guesses = ", num_guess)
# if abs(guess**2 - x) >= epsilon:
#     print("Failed on square root of", x)
#     print("Last guess was", guess)
# else:
#     print(guess, "is close to square root of", x)


# Finger Exercise - Even indexed characters

my_str = "abcdefghijk"
ans = ''

for i in range(len(my_str)):
    if i % 2 == 0:
        ans += my_str[i]
        
print(f"Even index character string: {ans}")

# Another solution
s = ''

for i in range(0, len(my_str), 2):
    s += my_str[i]
print(s)
































