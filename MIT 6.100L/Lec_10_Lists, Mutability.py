# -*- coding: utf-8 -*-
"""
Created on Tue Nov 17 00:25:33 2026

@author: Sunny
"""

# Ex - 

# def make_ordered_list(n):
#     """
#     n is a positive int
#     Return a list containing all ints in
#     order from 0 to n (inclusive)
#     """
#     myList = []
#     for i in range(0, n+1):
#         myList.append(i)
        
#     return myList

# print(make_ordered_list(6))

# Ex - remove element

# def remove_elem(L, e):
#     """
#     L is a list
#     Return a new list with elements in the same order
#     as L but without any elements equal to e.
#     """
#     myList = []
    
#     for i in L:
#         if i != e:
#             myList.append(i)


#     return myList

# L = [1, 2, 2, 2]
# print(remove_elem(L, 2)) 

# L = [1, 2, 2, 2]
# print(remove_elem(L, 1)) 
   
# L = [1, 2, 2, 2]
# print(remove_elem(L, 0))  


# Ex - count words in a sentence

# def count_words(sen):
    
#     """ sen is a string representing a sentence
#     Returns how many words are in s
#     """
    
#     L1 = sen.split(' ')
    
#     return len(L1)
        
    
    
# print(count_words("Hello it's me"))


# Sort words

# def sort_words(sen):
#     """sen is a sentence
#     Returns a list containing all the words
#     int sen but in alphabetical order
#     """
    
#     L = sen.split(' ')
#     L.sort()
    
#     return L

# print(sort_words("look at this photograph"))


# Ex

# def square_list(L):
    
#     for i in range(len(L)):
#         L[i] = L[i]**2
        
#     return L

# print(square_list([2, 3, 4]))

# Ex - Range returns something that behaves like a tuple

# Finger Exercise

def all_true(n, Lf):
    """ n is an int
        Lf is a list of functions that take in an int
        and return a Boolean
        
    Returns True if each and every function in Lf
    return True when called with n as a parameter.
    Otherwise returns False
    """
    def f1(n):
        return n % 2 == 0
    
    def f2(n):
        return n >= 0
    
    L = [f1(n), f2(n)]
    
    return L
    
    
    
# Examples
all_true()  # prints 6
































