# -*- coding: utf-8 -*-
"""
Created on Fri Nov 13 23:53:44 2026

@author: Sunny
"""

# Example 

# def is_triangular(n):
#     total = 0
    
#     for i in range(n+1):
#         total += i
#         if total == n:
#             return True
#     return False

# print(is_triangular(1))


# Example - bisection root

# def bisection_root(x):
#     epsilon = 0.01
#     low = 0
#     high = x
#     ans = (high + low) / 2
    
#     while abs(ans**2 - x) >= epsilon:
#         if ans**2 < x:
#             low = ans
#         else:
#             high = ans
#         ans = (high + low) /2.0
        
#     return ans



# def count_nums_with_sqrt_close_to(n, epsilon):
#     count = 0
#     for i in range(n**3):
#         sqrt = bisection_root(i)
#         if abs(n - sqrt) < epsilon:
#             print(i, sqrt)
#             count += 1
#         else:
#             print(i)
    
#     return count

# print(count_nums_with_sqrt_close_to(10, 0.1))
    

# Example

# def apply(criteria, n):
#     count = 0
#     for i in range(n+1):
#         if criteria(i):
#             count += 1
        
#     return count
    
    
# def is_even(x):
#     return x % 2 == 0


# how_many = apply(is_even, 10)

# print(how_many)

# Finger Exercise

# def same_chars(s1, s2):
#     """
#     s1 and s2 are strings
#     Returns boolean True is a character in s1 is also in s2, and vice 
#     versa. If a character only exists in one of s1 or s2, returns False.
#     """
#     # Your code here
    
#     ans1 = True
    
#     for c in s1:
#         if c not in s2:
#             ans1 = False
    
#     ans2 = True
    
#     for c in s2:
#         if c not in s1:
#             ans2 = False
            
#     return ans1 and ans2
        
 
    
# # Examples:
# print(same_chars("abc", "cab"))     # prints True
# print(same_chars("abccc", "caaab")) # prints True
# print(same_chars("abcd", "cabaa"))  # prints False
# print(same_chars("abcabc", "cabz")) # prints False


s1 = "abcabcd"
u1 = ""

# # for i in s1:
# #     if i not in u1:
# #         u1 += i
        
# # print(f"u1: {u1}")

s2 = "cdab"
# # u2 = ""

# # for i in s2:
# #     if i not in u2:
# #         u2 += i
        
# # print(f"u2: {u2}")
    
# ans = True
# for c in s1:
#     if c not in s2:
#         ans = False
        
# print(ans)




