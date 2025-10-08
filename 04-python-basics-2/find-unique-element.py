numbers = [1,2,2,2,3,4,5,6,7,5,3,3,2,3,24,3,4,3]
unique_numbers = []

for num in numbers:
    if numbers.count(num) == 1:
        unique_numbers.append(num)

print(unique_numbers)

