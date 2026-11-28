# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 22:05:01 2026

@author: Sunny
"""

# Mutating the LISTS

# def remove_all(L, e):
#     """
#     L is a list
#     Mutates L to remove all elements in the L
#     that re equal to e,
#     Returns None
#     """
    
#     Lnew = L[:]
#     L.clear()
    
#     for i in Lnew:
#         if i != e:
#             L.append(i)
            
#     # return L
    
    
    
# L = [1, 2, 2, 2]
# remove_all(L, 2)
# print(L)


# Operation on LISTS

# def remove_all(L, e):
#     while e in L:
#         L.remove(e)
        
# L = [1, 2, 2, 2]
# remove_all(L, 2)
# print(L)


# def remove_all(L, e):
    
#     for elem in L:
#         if elem == e:
#             L.remove(e)
            

# L = [1, 2, 2, 2]
# remove_all(L, 2)
# print(L)


# def remove_dups(L1, L2):
#     L1_copy = L1[:]
#     for e in L1_copy:
#         if e in L2:
#             L1.remove(e)
            
            
# L1 = [10, 20, 30, 40]
# L2 = [10, 20, 50, 60]

# remove_dups(L1, L2)
# print(L1)
# print(L2)

# ALIASING

# def remove_dups(L1, L2):
#     L1_copy = L1
#     for e in L1_copy:
#         if e in L2:
#             L1.remove(e)
            

# La = [10, 20, 30, 40]
# Lb = [10, 20, 50, 60]
# remove_dups(La, Lb)
# print(La)


# Finger Exercise

# def remove_and_sort(Lin, k):
#     """
#     Lin is a list of ints
#         k is an int >= 0
#     Mutates Lin to remove the first k elements in Lin and
#     then sorts the remaining elements in ascending order.
#     If you run out of items to remove, Lin is mutated to an empty list.
#     Does not return anything.
#     """
    
#     Lnew = Lin[:]
    
#     for i in range(len(Lnew)):
        
#         if len(Lnew) <= k:
#             Lin.clear()
#             return
#         elif i < k:
#             Lin.remove(Lin[i])
            
#     Lin.sort()
            

# # Examples
# L = [1, 6, 3]
# k = 1
# remove_and_sort(L, k)
# print(L)    # prints the list [3, 6]


############################################
################### AT HOME ######################
############################################
# def repeat(L, n):
#     """ L is a list of ints
#         n is a positive int
#     Mutates L to contain whatever elements L has right now repeated n times. """
#     # your code here
#     L *= n
        
    
# Lin = [1,2,3]
# repeat(Lin, 3)
# print(Lin)    # prints [1, 2, 3, 1, 2, 3, 1, 2, 3]

# Think about why the following solution does not work!
# def repeat(L, n):
#     """ L is a list of ints
#         n is a positive int
#     Mutates L to contain whatever elements L has right now repeated n times. """
#     # your code here 
#     Lnew = []
#     for i in range(n):
#         for e in L:
#             Lnew.append(e)
#     Lin = Lnew  # hint, even thought we reuse the name Lin here, we make it point to a NEW object!
    
# # Lin = [1,2,3]
# # repeat(Lin, 3)
# # print(Lin)   # prints [1, 2, 3] which is wrong!

















































