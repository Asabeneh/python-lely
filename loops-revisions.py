'''
Loop is very usefull when we want to solve repetitive problems

initial, condition, increment/decrement
0,  i < 10, i++
Python has two types of loops:
for
while
'''

odds = []
for n in range(1, 101, 2):
    odds.append(n)
   
print(odds)
print(list(range(1, 101, 2)))

evens = []
for n in range(0, 101, 2):
    evens.append(n)
print(evens)
print(list(range(0, 101, 2)))

print(' === For loop in reverse order === ')
# 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0

for i in range(10, 0, -1):
    print(i)