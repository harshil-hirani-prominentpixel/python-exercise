list  = [1,2,3,4,5,6,7,8,4,3]

list.append(9);  # append one element
list.extend([10,11,12]);  # append list
list.insert(0,0);  # Insert element in list. (index, value)
list.pop(); # Remove and return last element.
list.pop(5); # Remove specific index.
list.remove(9);  # Remove first occurrence of list.
print(f'Index of first value matching : { list.index(4)}'); #Index of first  value matching.
print(f'Count number of occurrence : { list.count(4) }',); # Number of occurrence.

list.sort(); # Sort the list at same place
print(f'Sort : ', list)

list.reverse(); # Reverse the list.
print(f'Reverse : ', list)


new_list = list.copy(); # Shallow copy of list.
print(f'shallow copy : ', new_list)
list.append(999)
print(f'updated shallow copy : ', new_list)

print(list); 

