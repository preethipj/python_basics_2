

from my_utils import line, remove_names_starting_with


line()
names = ['Vinod', 'Shyam',  'Jhon', 'Jane', 'Vijay', 'Vikram']
cities = list() #create an empty list
cities.append('Bangalore') #add an element to the list
cities.append('Chennai')
friends = 'Ramesh, vinay, harish, Jmaes, Kishore'
friends_list = friends.split(',') #split the string into a list of strings using the comma
print(f'{names=}')
print(f'{cities=}')
nums = (123, 94, 288, 599)
nums = list(nums) #convert the tuple to a list
print(f'{nums=}')

# list methods: append, cler, copy, count, extend, index, insert, pop, remove, reverse, sort
#heterogeneous list
emp = [1120, 'Kiran Rao', 'ADMIN', 4000, 1198, True]
print(f'{emp=}')
names.append('Suresh')
names.insert(0,'Mahesh') #add an element to the end of the list
names.insert(10000,'Raghu') #same as apend, if index is out of range.
print(f'{names=}')

print(f'{len(names)=}') #get the length of the list
print(f'{names[3]=}') #get the third element of the list
#print(f'{names[10000]=}') # raise index error, index out of range


#What is the index of a name 'Jhon'?
print(f'{names.index("Jhon")=}') #get the index of the first occurrence of the element in the list
#What is the index of a name "Praveen'? ('not in the list')
#print(f'{names.index("Praveen")=}') # value error, element not found in the list

name = 'Jhon'
if name in names: #check if the element is in the list
    print(f'names.index{name!r}= {names.index(name)}')
    names.remove(name) #remove the first occurrence of the element from the list
    #if the name does not exist, raises value error
    print(f'after deleting {name!r}, {names=}')
else:
    print(f'{name!r} does not belong to the list {names}')
#Avoid using these methods, as they sort, reverse the list in place.
#lose original values
#names.reverse()
#names.sort()

#Instead, use built in functions reversed and sorted
reversed_names = list(reversed(names)) 
sorted_names = sorted(names) #get the sorted list without modifying the original list

print(f'{reversed_names=}')
print(f'{sorted_names=}')
print(f'{names=}') #original list is not modified


#names = remove_names_starting_with(names, 'V')
#print(f'After removing names starting with "V": {names}')

line()