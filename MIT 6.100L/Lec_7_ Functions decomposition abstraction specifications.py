# -*- coding: utf-8 -*-
"""
Created on Wed Nov 11 22:25:08 2026

@author: Sunny
"""

# Example - Even number

# def is_even(i):
#     """
#     Input: i, a positive int
#     Returns True if i is even, otherwise False
#     """
#     # if i % 2 ==0:
#     #     return True
#     # else:
#     #     return False
    
#     return i % 2 == 0

# print(is_even(3))
# print(is_even(8))

# Example - Division

# def div_by(n, d):
#     """
#     n and d are ints > 0
#     Returns True if d divides n evenly and False otherwise
#     """
#     # if n % d == 0:
#     #     return True
#     # else:
#     #     return False
    
#     return n % d == 0

# print(div_by(10, 3))
# print(div_by(195, 13))


# print("Number between 1 to 10: even or odd")

# for i in range(1, 10):
#     if is_even(i):
#         print(i, "even")
#     else:
#         print(i, "odd")
        
        
# Example - 


# def sum_odd(a, b):
#     sum_of_odds = 0
#     for i in range(a, b+1):
        
#         if i %2 == 1:
#             sum_of_odds += i
            
#     return sum_of_odds
    
    
# print(sum_odd(2, 7))

# Exercise 1 - 

# def eval_quadratic(a, b, c, x):
#     """
#     a, b, c: numerical values for the coefficients of a quadratic equation
#     x: numerical value at which to evaluate the quadratic.
#     Returns the value of the quadratic a.x^2 + b.x + c
#     """
    
#     return a*x**2 + b*x + c

# print(eval_quadratic(1, 1, 1, 1))


# Exercise 2
def two_quadratics(a1, b1, c1, x1, a2, b2, c2, x2):
    """
    a1, b1, c1: one set of coefficients of a quadratic equation
    a2, b2, c2: another set of coefficients of a quadratic equation
    x1, x2: values at which to evaluate the quadratics
    Evaluates one quadratic with coefficients a1, b1, c1, at x1.
    Evaluates another quadratic with coefficients a2, b2, c2, at x2.
    Prints the sum of the two evaluations. Does not return anything.
    """
    
    print( (a1*x1**2 + b1*x1 + c1) + (a2*x2**2 + b2*x2 + c2))
    
two_quadratics(1, 1, 1, 1, 1, 1, 1, 1)
print(two_quadratics(1, 1, 1, 1, 1, 1, 1, 1))










    
