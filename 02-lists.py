# one way to join
new_str = "\n".join(["fore", "aft", "starboard", "port"])
print('join:', new_str)
name = "-".join(["García", "O'Kelly", "Davis"])
print(name)

# another way to join
name2 = (["García", "O'Kelly", "Davis"])
print('join:', "-".join(name2))

# if you skip commas, you get a string instead of a list
name2 = (["García" "O'Kelly" "Davis"])
print('join:', "-".join(name2))

'''
Some useful list methods include:

append() to add one item to the end
insert() to add an item at a specific position
pop() to remove an item, often the last one
remove() to delete a specific value
sort() and reverse() to reorder the list
extend() to add all items from another list
clear() to empty the list
index() to find the position of an item
count() to count occurrences of an item
copy() to create a shallow copy of the list
'''

print('\nList methods:')
# example of append
my_list = [1, 2, 3]
my_list.append(4)
print('append:', my_list)
# example of insert
my_list.insert(1, 1.5)
print('insert:', my_list)
# example of pop
my_list.pop()
print('pop:', my_list)
# example of remove
my_list.remove(1.5)
print('remove:', my_list)
# example of sort
my_list.sort()
print('sort:', my_list)
# example of reverse
my_list.reverse()
print('reverse:', my_list)
# example of extend
my_list.extend([5, 6])
print('extend:', my_list)
# example of clear
my_list.clear()
print('clear:', my_list)
# example of index
my_list = [1, 2, 3, 4, 5, 2, 2]
print('index:', my_list.index(3))
# example of count
print('count:', my_list.count(2))
# example of copy
my_list_copy = my_list.copy()
print('copy:', my_list_copy)