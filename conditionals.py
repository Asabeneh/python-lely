""" try:
    a = int(input('Enter a number: '))
    if a > 0:
        print(f'{a} is a positive number')
    elif a == 0:
        print(f'{a} is zero')
    elif a < 0:
        print(f'{a} is a negative number')
    else:
        print(f'{a} is not a positive number')
except:
    print('The system accept only numbers') """
    
    
""" weather = input('What is the weather like today? ').lower()
if weather =='rainy':
    print('Go out with an umbrella')
elif weather == 'sunny':
    print('It seems a shinny day, you can go out freely.')
elif weather == 'cloudy':
    print('There might be rain')
elif weather == 'stormy':
    print('Watch out it might be a very stormy day')
elif weather == 'snowy':
    print('It could be very slippery')
elif weather == 'foggy':
    print('Watch out there might be limited visibility')

else:
    print('No one knows the weather today') """
    
age = int( input('Enter your age: '))
gender = input('You gender: ').lower()
qualification = input('Enter your level of study?').lower()

if age < 21 and gender == 'male':
    print('You are not yet ready for marriage.Thanky!')
elif age > 24 and gender == 'female' and qualification == 'bsc':
     print(f'{age} is prefect age for marriage')
elif age > 21 and gender == 'female':
     print(f'{age} might not be the preferct, but it may work')
elif age > 24 and gender == 'female':
    print('This is a good age for marriage')
else:
    print('')

    