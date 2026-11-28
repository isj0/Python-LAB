# -*- coding: utf-8 -*-
"""
Created on Mon Nov 16 00:24:12 2026

@author: Sunny
"""


# Example - Anonymous functions - Lambda

# def apply(criteria, n):
#     count = 0
    
#     for i in range(n+1):
#         if criteria(i):
#             count += 1
#     return count

# def is_even(x):
#     return x % 2 == 0

# print(apply(is_even, 10))


# print("Apply with anon function:", apply(lambda x: x%2 == 0, 10))


# print((lambda x: x%2 == 0) (10))

# Example - do twice

# def do_twice(n, fn):
#     return fn(fn(n))

# print(do_twice(3, lambda x: x**2))

# Examples - Tuples

# def quotient_and_remainder(x, y):
#     q = x // y
#     r = x % y
    
#     return (q, r)

# both = quotient_and_remainder(10, 3)
# print(both)
# (quot, rem) = quotient_and_remainder(5, 2)
# print(f"Quotient: {quot} and remainder: {rem}")

# Example - count and return vowels  and consonants

# def char_counts(s):
    
#     vowels = "aeiou"
    
#     (c, v) = (0, 0)
    
#     for char in s:
        
#         if char in vowels:
#             v += 1
#         else:
#             c += 1
    
#     return (v, c)

# print(char_counts("abcdeif"))


# Example - *notation - tuple as a parameter

# def mean(*args):
#     tot = 0
#     for a in args:
#         tot += a
    
#     return tot/len(args)

# print(mean(1, 2, 3, 4, 5, 6))

# print(mean(6, 0, 9))

# Finger Exercise - Dot Product

# def dot_product(tA, tB):
#     """
#     tA: a tuple of numbers
#     tB: a tuple of numbers of the same length as tA
#     Assumes tA and tB are the same length
#     Returns a tuple where the:
#     * first element is the length of one of the tuples
#     * second element is the sum of the pairwise products of tA and tB
#     """
    
#     l = len(tA)
#     sum = 0
    
#     for i in range(l):
#         sum += tA[i] * tB[i]
        
#     return (l, sum)
    
    
    
    
# # Examples
# tA = (1, 2, 3)
# tB = (4, 5, 6)
# print(dot_product(tA, tB))  # prints (3, 32)

# Example - Sum and products

# def sum_and_prod(L):
#     """
#     L is a list of numbers
#     Return a tuple where the first value is the 
#     sum of all elements in L, and the second value
#     is the product of all the elments in L
#     """
    
#     sum = 0
#     prod = 1
    
#     for i in L:
#         sum += i
#         prod *= i
        
#     return (sum, prod)


# print(sum_and_prod([4, 6, 2, 5]))

# At home exercises

# Trace this code:
# Figure out what it returns and then run it to check yourself.
# def always_sunny(t1, t2):
#     """ t1, t2 are non-empty """
#     sun = ("sunny", "sun")
#     first = t1[0] + t2[0]
#     return (sun[0], first)

# print(always_sunny(('cloudy' ), ('cold',)))  # ?

# def max_of_both(n, f1, f2):
#     """ n is an int
#         f1 and f2 are functions that take in an int and return a float
#     Applies f1 and f2 on all numbers between 0 and n (inclusive). 
#     Returns the maximum value of all these results.
#     """
#     # your code here
    
#     maxval = f1(0)
#     for i in range(n+1):
#         if f1(i) > maxval:
#             maxval = f1(i)
#         if f2(i) > maxval:
#             maxval = f2(i)
            
#     return maxval

# print(max_of_both(2, lambda x:x-1, lambda x:x+1))  # prints 3
# print(max_of_both(10, lambda x:x*2, lambda x:x/2))  # prints 20




# def sublist_sum(L):
#     """ L is a list whose elements are lists with int elements
#     Returns the sum of all int elements. """
#     # your code here
    
#     sum = 0
    
#     for i in L:
#         for j in i:
#             sum += j
            
#     return sum

# print(sublist_sum([[1,2], [4,5,6]])) # prints 18


















