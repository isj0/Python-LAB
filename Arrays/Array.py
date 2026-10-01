from array import *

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

arr = array( 'i', [] )

n = int(input('Enter a number: '))

for i in range(0, n):
    arr.append(int(input('enter next input: ')))

for x in arr:
    print(x, end=" ")