from array import *
import numpy as np

# val = array('i', [1, 2, 3, 4, 5, 6])

# for i in range(len(val)):
#     print(val[i], end=' ')

# enhanced for loop

# for x in val:
#     print(x, end=', ')

# print()
# print(val.typecode)

# val.reverse()

# for x in val:
#     print(x, end=', ')

# print('\n------')

# val.insert(1, 50)
# for x in val:
#     print(x, end=', ')
# print('\n------')

# val.append(100)
# for x in val:
#     print(x, end=', ')
# print('\n------')

# val[1] = 20
# for x in val:
#     print(x, end=', ')
# print('\n------')

# copyArray = array(val.typecode, (x*2 for x in val) )

# for x in copyArray:
#     print(x, end=', ')
# print('\n------')

# copyArray.pop(3)
# for x in copyArray:
#     print(x, end=', ')
# print('\n------')

# copyArray.pop()
# for x in copyArray:
#     print(x, end=', ')
# print('\n------')

# copyArray.remove(40)
# for x in copyArray:
#     print(x, end=', ')
# print('\n------')


# a = val[2: -3]

# for x in a:
#     print(x, end=', ')

# print()

# a = val[::-1]

# for x in a:
#     print(x, end=', ')

# print()

# arr = array( 'i', [] )

# n = int(input('Enter a number: '))

# for i in range(0, n):
#     arr.append(int(input('enter next input: ')))

# for x in arr:
#     print(x, end=" ")

# arr = array( 'i', [12, 23, 45, 1, 143, 134, 547])

# i = arr.index(134)

# print(i)

# val = np.linspace(10, 100, 10)

# val = np.arange(10, 20, 1)

# val = np.logspace(10, 20, 2)

# val = np.zeros(5)

# val = np.ones(5)

# val = np.full(5, 5)

one = np.array([10, 20, 40])
two = np.array([ [1, 2, 3], [4, 5, 6], [7, 8, 9] ])

for i in two[0]:
    print(i)
    print(('-----'))
    for j in two[1]:
        print(j)
    

print()