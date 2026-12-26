'''
WHILE LOOPS: Use this loop if we don't know how many times to iterate

initial, condition, increment
'''
print('==== This is from for loop ====')
for i in range(11):
    print(i)
    
  
print('**** This is from while loop *****')  
n = 0 
while n < 11:
    print(n)
    n = n  + 1
    

print('***** Printing reverse order from while loop ******') 

n = 10
while n > -1:
    print(n)
    n = n - 1
    
    
""" names = []
while True:
    name = input('Enter a name: ')
    if name == 'q' or name =='quit':
        break
    names.append(name)
print(names) """

'''
How about if I ask you to generate a random user id:
axz1bcx-0ghi

'''
import random 


letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789' # 62
print(len(letters))

id = ''
for i in range(24):
    index = random.randint(0, 61)
    random_letter = letters[index]
    id = id + random_letter
print(id)
  
# break and continue
nums = [0, 2, -5, 3, 4, 6]

for num in nums:
    if num < 0:
        break 
    print(num)
    
for num in nums:
    if num < 0:
        continue 
    print(num)




