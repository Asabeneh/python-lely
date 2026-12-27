'''
Function: is a block of code that can perform a certain task.

'''
from countries import countries
def do_something(task):
    return f'I am {task}.'

print(do_something('teaching'))
print(do_something('learning'))
print(do_something('running'))
print(do_something('playing football'))

'''
If I ask you to create a function that takes to paramaters a and b and return the sum of these numbers, you may call the name of the function: add_two_nums

'''
def add_two_num(a, b):
    return a + b 

print(add_two_num(1, 99))
print(add_two_num(-45, 50))
print(add_two_num(0.5, 9.5))


def add_all_nums(n):
    total = 0
    for i in range(n+1):
        total = total + i
    return total

print(add_all_nums(100))

def filter_positives(lst):
    positive_nums = []
    for num in lst:
        if num > 0:
            positive_nums.append(num)
    return positive_nums


nums = [0, -2, 4, 5, 3, 8, 6, -7]
print(filter_positives(nums))


def find_countries_with_two_words(countries):
    lst = []
    for country in countries:
        splited_country = country.split()
        length = len(splited_country)
        if length > 1:
            lst.append(country)
    return lst

print(find_countries_with_two_words(countries))

'''

'''

def filter_countries_by_initials(initial):
    lst = []
    for country in countries:
        if country.startswith(initial):
            lst.append(country)
    return lst, len(lst)
print(filter_countries_by_initials('A'))
print(filter_countries_by_initials('B'))
print(filter_countries_by_initials('S'))
            
        
def calculate_area_of_circle(radius):
    pi = 3.14
    return pi * radius ** 2


   





  


