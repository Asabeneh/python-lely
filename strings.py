'''
What is string?
- A python data type that has single, double, multiple quotes.
- It can be just a single character or that can span into many pages.
'''
letter = 'a'
print(letter)
print(len(letter))


empty_string = ''
print(empty_string, len(empty_string))

letters = 'abcdefghijklmnopqrstuvwzyz'
print(letters, len(letters))
print(letters.upper())

'''
# sequence and we can access each character using index
index starts from 0
and last index is the length of the string minus 1
'''

word = 'Python' 
print(word, len(word))
print(word.lower())
print(word.upper())
print(list(word))
print(list(letters))
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])

length = len(word)
print(length)
last_index = length - 1
print(word[last_index]) # print(word[5])
print(word[0:2])
print(word[:2])
print(word[2:5])
print(word[2:])
print(word[-1])
print(word[-2])
print(word[-4:-1])

# String concatenation

first_name = 'Asabeneh'
last_name = 'Yetayeh'
full_name = first_name + ' ' + last_name
age = 75
role = 'Fullstack Engineer'
print('I am ' + full_name + '. ' + 'I am a ' + role + '. ' + 'I am ' + str(age) + ' years old.')

# 3.6
print(f'I am {full_name}. I am a {role}. I am {age} years old.')
a = 4 
b  = 3
print(f'{a} + {b} = {a + b}')
print('{} + {} = {}'.format(a, b, a + b))
print('%d + %.1f = %.1f' %(a, b, a+b))
print(f'{a} - {b} = {a - b}')
print(f'{a} x {b} = {a * b}')
print(f'{a} / {b} = {a / b}')
print(f'{a} ^ {b} = {a ** b}')





'''
I am Asabeneh Yetayeh. I am a Fullstack Engineer. I am 75 years old.

'''
# Escape characters
print('My daily activities:\n\t - I like to go to school.\n\t - Then after, I will go the supermarket.\n\t - Then I will do some shopping.')
print('Day 1\tDay 2\tDay 3')
print('10\t20\t30')
print('1\t2\t3')

print('\\')

print('I don\'t like to go out.')
print("The saying \"An apple a day keeps the doctor way\" is very old")

# String Methods

txt = 'Thirty days of Python'
print(txt.upper())
print(txt.lower())
print(txt.title())
print(txt.swapcase())
print(txt.split())
print(txt.replace('Thirty','Hundred'))
print(txt.lower().count('th'))
print(txt.startswith('Thirty'))
print(txt.endswith('Python'))
print('days' in txt)
print('on' in txt)
print('land' in 'Finland')

challenge = 'thirty\tdays\tof\tpython'
print(challenge.expandtabs())   # 'thirty  days    of      python'
print(challenge.expandtabs(24)) # 'thirty    days      of        python'

print(txt.find('t'))
print(txt.rfind('t'))
print(txt.find('z'))  # if the character is not found it gives -1
print(txt.index('t'))
print(txt.rindex('t'))
# print(txt.index('z')) # if the character is not found it raises an error

print('abc'.isalpha())
print('123'.isalpha())
print('abc123'.isalnum())
print('123'.isnumeric())

web_tech = ['HTML', 'CSS', 'JavaScript', 'React']
print('_'.join(web_tech))
print('           This is gonna be great. I just like it.')
print('           This is gonna be great. I just like it.'.strip())
print('Python is awesome.')