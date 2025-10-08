list = [1,2,2,2,3,4,5,6,7,5,3,3,2,3,24,3,4,3]
duplicate_removed_list = []


for i in list:
    if i not in duplicate_removed_list:
        duplicate_removed_list.append(i)

print(duplicate_removed_list)

