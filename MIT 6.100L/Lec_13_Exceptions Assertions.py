# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 23:43:59 2026

@author: Sunny
"""

# Handling Exceptions

# def sum_digits(s):
#     total = 0
#     for char in s:
#         try:
#             val = int(char)
#             total += val
#         except:
#             print("Can't convert", char)
            
#     return total

# print(sum_digits('01234abc'))


# def divide_nums1():
#     try:
#         a = int(input("number1: "))
#         b = int(input("number2: "))
#         print(a/b)
#     except:
#         print("Bug in user input.")
        
        
# divide_nums1()


# def divide_nums2():
#     try:
#         a = int(input("number1: "))
#         b = int(input("number2: "))
#         print("a / b = ", a/b)
#         print("a+b = ", a+b)
#     except ValueError:
#         print("Could not convert to a number.")
#     except ZeroDivisionError:
#         print("Can't divide by zero.")
#         print("a/b = infinity")
#         print("a+b = ", a+b)
#     except:
#         print("Something very wrong went there.")
        
#     else:
#         print("Success")
        
# divide_nums2()


# def sum_digits_raise(s):
#     total = 0
#     for char in s:
#         try:
#             val = int(char)
#             total += val
#         except:
#             raise ValueError("String contained a character.")
#     return total

# print(sum_digits_raise("123abc"))


# def pairwise_div(Lnum, Ldenom):
    
#     assert len(Lnum) == len(Ldenom), "lists length are diffferent"
#     assert len(Lnum) != 0 and len(Ldenom) != 0, "empty list"
    
#     L = []
#     # L = [Lnum[i] / Ldenom[i] for i in range(len(Lnum))]
    
    
#     for i in range(len(Lnum)):
        
#         try:
#             L.append(Lnum[i] / Ldenom[i])
#         except:
#             raise ValueError("nice message")
    
        
#     return L
    
    
# L1 = []
# L2 = []

# # L1 = [4, 5, 6]
# # L2 = [1, 0, 3]

# print(pairwise_div(L1, L2))



# ASSERTIONS - defensive programming tool

# def sum_digits3(s):
    
#     assert len(s) != 0, "s is empty"
    
#     total = 0
    
#     for char in s:
        
#         try:
#             val = int(char)
#             total += val
#         except:
#             raise ValueError("string contained a character")
            
#     return total


# print(sum_digits3(""))
# print(sum_digits3("123"))


# def get_stats(class_list):
#     new_stats = []
    
#     for stu in class_list:
#         new_stats.append([stu[0], stu[1], avg(stu[1])])
#     return new_stats

# def avg(grades):
#     assert len(grades) != 0, "no grades data"
#     return sum(grades)/len(grades)


# L = [[['peter', 'parker'], [80.0, 70.0, 85.0]],
# [['bruce', 'wayne'], [100.0, 80.0, 74.0]]]

# print(get_stats(L))


# Finger Exercises

def sum_str_lengths(L):
    """
    L is a non-empty list containing either: 
    * string elements or 
    * a non-empty sublist of string elements
    Returns the sum of the length of all strings in L and 
    lengths of strings in the sublists of L. If L contains an 
    element that is not a string or a list, or L's sublists 
    contain an element that is not a string, raise a ValueError.
    """
    # Your code here  
    
    total = 0
    
    # try:
        
    #     for i in range(len(L)):
    #         for j in range(len(L[i])):
    #             total += len(L[i][j])
    
    # except:
    #     raise ValueError("not a string or a sublist")
    
    
    
    for i in L:
        if type(i) == str:
            total += len(i)
        elif type(i) == list:
            for e in i:
                if type(e) == str:
                    total += len(e)
                else:
                    raise ValueError
        else:
            raise ValueError
        
    return total
    

# Examples:
print(sum_str_lengths(["abcd", ["e", "fg"]]))  # prints 7
print(sum_str_lengths([12, ["e", "fg"]]))      # raises ValueError
print(sum_str_lengths(["abcd", [3, "fg"]]))    # raises ValueError

















































