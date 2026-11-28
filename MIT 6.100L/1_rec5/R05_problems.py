# Problem 1: Given a list of numbers. Write a function to turn every item of 
# a list into its square.
def square_list(my_list):
    
    for i in range(len(my_list)):
        my_list[i] = my_list[i] ** 2
        
    return my_list

# test
# print(square_list([1, 2, 3, 4]))
# print(square_list([10, 12, 13]))



# Problem 2: Write a Python program to concatenate element-wise 
# three given lists of same length
# Original lists:
list1 = ['0', '1', '2', '3', '4']
list2 = ['red', 'green', 'black', 'blue', 'white']
list3 = ['100', '200', '300', '400', '500']
# Expected output : ['0red100', '1green200', '2black300', '3blue400', '4white500']

def concatenate_lists(list_a, list_b, list_c):
    
    result = []
    
    for i in range(len(list_a)):
        s = ''
        s += list_a[i]
        s += list_b[i]
        s += list_c[i]
        
        result.append(s)
            
    return result   

# test
# print(concatenate_lists(list1, list2, list3))




# Problem 3: Write a function to shift a given list to the right or left 
# direction by a specified amount. Direction, rotation amount, and a 
# list of integers should be inputs to the function.
# e.g. 
# Input list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Rotate the input list in left direction by 2:
# [3, 4, 5, 6, 7, 8, 9, 10, 1, 2]
# Rotate the input list in Right direction by 4:
# [7, 8, 9, 10, 1, 2, 3, 4, 5, 6]

# edit this to be "right" or "left"
direction = "right" 

def rotate_list(input_list, direction, shift):
    
    result = []
    shift %= len(input_list)
        
    if direction == "right":
        L1 = input_list[-1*shift:]
        L2 =input_list[:-1*shift]
        result = L1 + L2
    elif direction == "left":
        L1 = input_list[:shift]
        L2 = input_list[shift:]
        result = L2 + L1
    else:
        print("Invalid direction")
        
    return result

# test 
input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(rotate_list(input_list, "right", 14))
print(rotate_list(input_list, "left", 4))

# Shift Left
# L1 = input_list[:2]
# L2 = input_list[2:]
# L = L2 + L1
# print(L)

# Shift right
# input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# L1 = input_list[-4:]
# L2 = input_list[:-4]
# L = L1 +L2
# print(L)

