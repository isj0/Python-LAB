# -*- coding: utf-8 -*-
"""
Created on Thu Nov  5 20:49:17 2026

@author: Sunny
"""

# Example 1 - while Loops

# n = 0
# where = input("You are in the Lost Forest. GO left or right? ")
# while where == "right":
#     n = n + 1
#     if n > 2:
#         print(":(")
#     where = input("You are in the Lost Forest. GO left or right? ")
# print("You got out of the Lost Forest! \o/")

# Example 2 - Factorial

# x = int(input("Enter a number: "))
# i = 1
# factorial = 1

# while i <= x:
#     factorial *= i
#     i += 1
    
# print(f"{x} factorial is {factorial}")

# Example 3 - running sum

# mysum = 0
# for i in range(10):
#     mysum += i
# print(mysum)

# Example 4 - factorial using for loop
# x = 4
# factorial = 1
# for i in range(1, x+1):
#     factorial *= i
    
# print(f"{x} factorial is {factorial}")

# Finger Exercise

N = int(input("Enter a natural integer (1 - 10): "))

for i in range(N):
    print("Hello world...")