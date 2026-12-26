'''
We need loops to solve repetive problems.

'''
from countries import countries

for country in countries:
    print(country, country.upper(), country.upper()[:3])

fruits = ['banana', 'orange', 'mango', 'lemon']  
for fruit in fruits:
    print(fruit, fruit.upper(), fruit[0])
    
'''
I want you to sum all the numbers from 0 to 100

'''
numbers = list(range(101))
print(numbers)
total = sum(numbers)
print(total)

total = 0
for i in range(101):
    total = total + i
print(total)

nums = [0, -2, 4, 5, 3, 8, 6, -7]

positive_nums = []
for num in nums:
    if num > 0:
        positive_nums.append(num)
print(positive_nums)

