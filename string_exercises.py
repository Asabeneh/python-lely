'''
1. Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
2. Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
3. Declare a variable named company and assign it to an initial value "Coding For All".
4. Print the variable company using _print()_.

'''
# 1
print('Thirty ' + 'Days ' + 'Of ' + 'Python')
print(f"{'Thirty'} {'Days'} {'Of'} {'Python'}")
print('{} {} {} {}'.format('Thirty', 'Days', 'Of', 'Python'))
print('%s %s %s %s' %('Thirty', 'Days', 'Of', 'Python')) # 2.7

# 2
print('{} {} {}'.format('Coding', 'For' , 'All'))

# 3
company = "Coding For All"
# 4
print(company)