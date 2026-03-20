import math

from my_utils import line

line()
nums = [10, 12, 39, 82, 855, 22, 58, 68, 1, 58]


#when we need to
#1. convert/transform elements of one list into another
#2. filter a list
#3. Combintion of both

# [elements_to_append fo each_element from collection]
squares = [n*n for n in nums]
square_roots = [math.sqrt(num) for num in nums]

print(f'{nums=}')
print(f'{squares=}')
print(f'{square_roots=}')


names = ['vinod Kumar', 'Shyam Sundhar', 'Suresh Kamath', 'rohit', 'Rahul']
names = [name.title() for name in names] #convert the first letter of each word to uppercase
print(f'{names=}')


nums_str = '10, 409, 683, 38, 689, 70, 223'
nums = nums_str.split(',') #split the string into a list of strings using the comma
print(f'{nums=}')

nums =[int(n) for n in nums_str.split(',')] 
print(f'{nums=}')


#[elements_to_append for each_element in collection if condition]
even_nums = [num for num in nums if num%2 == 0]
odd_nums = [a for a in nums if a%2 != 0]

print(f'{even_nums=}')
print(f'{odd_nums=}')


emps = 'vinod;vinay;anil;arun;ramesh;vishal;vikram;rajesh;vineeth'
emps1 = ','.join([e.upper() for e in emps.split(';') if e.startswith('v')])
print(f'{emps=}')
print(f'{emps1=}')
line()