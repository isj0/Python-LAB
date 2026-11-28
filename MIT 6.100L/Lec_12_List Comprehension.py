# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 23:28:46 2026

@author: Sunny
"""

# List Comprehensions



# def f(L):
#     # Lnew = []
    
#     # for e in L:
#     #     if e % 2 == 0:
#     #         Lnew.append(e**2)
    
#     Lnew = [e**2 for e in L if e % 2 == 0]
            
#     return Lnew

# L = [10, 20, 12, 13, 1, 17]
# print(f(L))

# print([e**2 for e in range(8) if e % 2 == 0])

# print([[e, e**2] for e in range(4) if e%2 != 0])

# print([len(x) for x in ['xy', 'abcd', 7, '4.0'] if type(x) == str])



# Default Parameters



# Functions returning Functions

# def make_prod(a):
#     def g(b):
#         return a*b
#     return g


# print(make_prod(2)(3))

# doubler = make_prod(2)
# val = doubler(3)
# print(val)

# Finger Exercise

def count_sqrts(nums_list):
    """
    nums_list: a list
    Assumes that nums_list only contains positive numbers and there are no duplicates
    Returns how many elements in nums_list are exat squares of elements in the same list, including itself.
    """
    
    count = 0
    
    for i in nums_list:
        if i**2 in nums_list:
            count += 1
    
    
            
    return count

print(count_sqrts([3, 4, 2, 1, 9, 25]))
    
    
    






















