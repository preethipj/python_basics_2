def dirr(obj):
    #old_attributes = __builtins__.dir(obj) #get the list of attributes of the object
    attrs = [] #new list of object
    for at in dir(obj): #for each attribute in the list of attributes
        if not at.startswith('__'): #if the attribute does not start with __
            attrs.append(at) 
    return attrs#add the attribute to the new list of attributes

#use lambda expressions in place of a function that has only return statement
#variable = lambda argument_list: return_expression
dirr = lambda obj: [at for at in dir(obj) if not at.startswith('__')]
square = lambda x: x*x

# from my_utils import dirr
# dirr(str) #get the list of attributes of the str class without the built-in attributes that start with __

line = lambda ch='_', size=80: print(ch*size) #print a line of characters of a given size

def remove_names_starting_with(names, start_str):
    temp=[]
    for name in names:
        if not name.startswith(start_str):
            temp.append(name)
    return temp