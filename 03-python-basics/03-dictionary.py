person = {
    "name" : "Harshil",
    "age" : 22,
    "skills" : [ "Python", "JS" ]
}

print(person["skills"])


# using dict() constructor
another_Person = dict(num1 = 10, num2 = 20) 

# From list of tuples
person2 = dict([("name","Harshil Hirani"), ("age",22)])
print(person2)

# From keys with default
person3 = dict.fromkeys(["a","b","c"], 0)
print(person3)

person4 = person.copy()
print(person4)

# Get skills
print(person4.get("skills"))  

# Return view object of (key, value) pair
for details in person3.items():
    print(details)

find_key = { "num1" : 10, "num2" : 20, "num3" : 30 } # Find keys
print(find_key.keys())

find_key.pop("num2") # Specific key and value remove.
print(find_key)

find_key.popitem(); #Remove and return last inserted(key, value) pair.
print(find_key)

print(find_key.values()) # Return an array of values.

