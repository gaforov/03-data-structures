# Slice and Dice with Lists
months = ['January', 'February', 'March', 'April', 'May', 'June',
          'July', 'August', 'September', 'October', 'November', 'December']

q3 = months[6:9]  # starts at index 6, stops before index 9
print(q3)

first_half = months[:6] # starts at index 0, stops before index 6
print(first_half)

greeting = 'Hello there'

print(len(greeting), len(months)) # len() of string returns number of characters, len() of list returns number of items in the list 

print('her' in greeting) # checks if substring 'her' is in the string greeting, returns True or False
print('her' not in greeting) # checks if substring 'her' is not in the string greeting, returns Trueor False   
print('Sunday' in months) # checks if 'Sunday' is in the list of months, returns True or False


print('-- in & not in --')
print(5 not in [1, 2, 3, 4, 6])
print(5 in [1, 2, 3, 4, 6])