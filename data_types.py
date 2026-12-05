'''
Python data types:
- Number(int, float, complex)
- String
- Boolean: True or False
- List
- Tuples
- Set
- Dictionaries


'''
# Numbers (int) : . . . -5, -4, -3, -2, -1,  0, 1, 2, ,3 ,4, 5 ...
print(10, type(10))
print(120, type(120))
print(-5, type(-5))

# Number(float)  0.1, 0.001, -0.1, 9.81, 3.14
print(9.81, type(9.81))
print(3.14, type(3.14))

# Number(complex): 
print(1 + 2j, type(1 + 2j))
print(2j, type(2j))

# Booleans: True or False
print(True, type(True))
print(False, type(False))
print(type(True == True))
print(type(2 ** 3 == 8))

# Strings: any data under a single, double, or tripple quote
# String could be just a single character or a text that span to different pages
print('a', type('a'))
print('apple', type('apple'))
print('I love people', type('I love people'))

# List: It index, order and muttable/modifiable
nums = [1, 2, 3, 4]
print(len(nums))
print(nums[0])
print(nums[1])
print(nums[2])
print(nums[3])
nums[0] = 100
print(nums)
nums[3] = 40
print(nums)

names  = ['Abebe','Helen','Kebede']
mixed_data_types = [9.81, 3.14, 100, True, 'Asab', [1, 2, 3], (1, 2, 3), {1, 2, 3, 4}, {'name':'Asab','age':70, 'country':'Ethiopia'}]

# Set - it doesn't have order or index but it is muttable
print(set(), type(set()))
print({1,2,3,3,3}, type({1,2,3}))

# Tuple: a type of data that cannot be changed or modified
# It is indexed and order
print(type(('Asab','Ethiopia', 'Finland'))) 
print(('Asab','Ethiopia', 'Finland')[2])

# Dictionary
user = {
    'name':'Asab',
    'username':'Asab',
    'password':'123123',
    'created_at':'22 November 2026 10:23',
    'gender':'Male',
    'date_of_birth':'28 November 1926'
}
print(type(user))
print(user['name'])
print(user['password'])

