"""
A 'dict' is a collection of key-value pairs.
Each key value is called an item.
In Java/C# they are equivalent to map<k, V> and in Javascript it is equivalent to an obj.
Keys must be immutable, and are unique.
Ulike the list, which is accessible using index, dict elements are accessed using keys.

"""
from pprint import pprint

from my_utils import line
line()
# create a dict using constructor
p1= dict(name ='Vinod Kumar', age = 52, married = True, Phones = ["6377754604"])

# create a dict using {} notation
p2 = {'name': 'vinod', 'age': 30, 'married': True, 'phones': [9876543210]}

#keys can be any immutable types
p3 = {45: 'Rohit', 18: 'virat', 10: 'Sachin'}

print(f'{p1=}')
print(f'{p2=}')
print(f'{p3=}')

#access a value using key (may result in key error)
print(f'{p1["name"]=}')
#print(f'{p1["names"]=}') # email is not a key p1
print(f'{p1.get("phones")=}')
print(f'{p1.get("email")=}') 
print(f'{p1.get("email", "nobody@xmpl.com")=}') 

#add a new key/value pair(or replace an existing one)
p1['email'] = "vinod@vinod.co"
p1["city"] = "Bangalore"
p1["name"] = "Vinod Kumar"

pprint(p1)
print(f'{p1 = }')
print(f'{p1.keys()=}')
print(f'{p1.values()=}')
print(f'{p1.items()=}')


line()

print("p1 has these keys")
for keys in p1.keys():
    print(keys)
line()

line()

print("p1 has these values")
for value in p1.values():
    print(value)

line()

print("p1 has these items")
for item in p1.items():
    print(item)

line()

p1.popitem()
print(f'{p1=}')

line()

removed_item = p1.popitem()
print(f'{removed_item=}')
print(f'{p1=}')

if 'email' in p1: # same as --> id 'email' in p1.keys():
    deleted_email = p1.pop('email')
    print(f'{deleted_email=}')
    print(f'{p1=}')
else:
    print('no key called "email" ')

line()

point1 = {'x': 10, 'y': 20}
point2 = {'x': 20, 'z': 20}
point1.update(point2) 
print(f'{point1=}')

line()

emp_keys = ['emp_id', 'name', 'dept', 'salary']
emp1 = dict.fromkeys(emp_keys) #create a dict with keys from the list and values as None
print(f'{emp1=}')

line()
emp1_vals = [1120, 'Kiran Rao', 'ADMIN', 4000]
#zip(emp_keys, emp1_vals) #get a list of tuples of keys and values
#--> [('emp_id', 1120), ('name', 'Kiran Rao'), ('dept', 'ADMIN'), ('salary', 4000)]

emp1 = dict(zip(emp_keys, emp1_vals)) #create a dict from the list of keys and values
print(f'{emp1=}')

line()