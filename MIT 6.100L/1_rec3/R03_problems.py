# Problem 1 - Bisection Search Practise
# Write a program using bisection search to find the forth root of a number inputted by the 
# user. Print the forth root calculated with max error of 0.01. 

# x = float(input("Using bisection search calculate the forth root of: " ))
# epsilon = 0.01
# low = 0
# high = x
# ans = (high + low) / 2

# while abs(ans**4 - x) >= epsilon:
    
#     if ans**4 >= x:
#         high = ans
#     else:
#         low = ans
        
#     ans = (high + low) / 2
    
# print(f"The forth root of {x} is: {ans}")




# Problem 2 - Functions 
# Write a Python function to check whether a number falls in a given range. 

# def in_range(num, target, r):
#     return abs(num - target) <= r

# print(in_range(12, 9, 1))     




# Problem 3 - Functions 
# Write a Python function to check whether a number is perfect or not.
# (In number theory, a perfect number is a positive integer that is equal 
# to the sum of its proper positive divisors, excluding the number itself).

# N = int(input("Enter a number (to find if it is a perfect number): "))

# sum = 0

# for i in range(1, N):
#     if N % i == 0:
#         sum += i

# if sum == N:
#     print(f"{N} is a perfect number..")
# else:
#     print(f"{N} is not a perfect number..")





# Problem 4 - Approximation Algorithm (see Lecture 5 slides for similar problem)
# Write an approximation algorithm to calculate the forth root of some 
# number inputted by the user. 
# Print the result and the number of iterations required to reach that result. 
# The program should not accept negative numbers. Initial parameters epsilon 
# (i.e. accuracy), initial guess, increment and num_guesses are defined below.

# example initial parameters
epsilon = 0.01
ans = 0.0
increment = 0.001
num_guesses = 0

x = float(input("Enter a number to compute its forth root: "))

if x < 0:
    print("Enter positive numbers only..")
else:
    
    while abs(ans**4 - x) >= epsilon and ans**4 <= x:
        ans += increment
        num_guesses += 1

    print(f"Number of guesses: {num_guesses}")
    print(f"{ans} is close to the forth root of {x}..")


