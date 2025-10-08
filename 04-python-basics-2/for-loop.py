# Iterate from for loop.
nums = [1,2,3,4,5,6,7,8,9,10]
for i in nums:
    print(i, end = ' ')
print()

# Iterate from via list.
for i in [0,1,2,3,4,5,6,7,8,9,10]:
    print(i, end = ' ')
print()

for i in "HarshilHirani":
    print(i, end=' ')
print()

# Using while loop.
i=1
while i <= 10 :
    print(i, end = ' ')
    i+=1
print()

# Using continue keyword.
i=1
while i <= 10:
    if i % 2 != 0:
        i += 1
        continue
    else:
        print(i, end = ' ')
        i += 1
    i+=1
print()

# Using break keyword.
i=1
while i <= 10:
    if(i == 6 ):
        break
    print(i, end = ' ')
    i += 1
print()

# Using Range.
for i in range(10):
    print(i, end = ' ')
print()

# Using range 1 to 10.
for i in range(1,11): 
    print(i, end = ' ')
print()

# Dictionary 
person = { "name": "Harshil", "age": 22 }
for key, value in person.items():
    print(key, ":", value)




