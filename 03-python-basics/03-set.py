# No duplicate is allowed.
# Element must be immutable(int, float, str, tuple of immutables).
# A set itself is mutable(we can add/remove items).

s1 = set()
print(s1)

s2 = set([1,2,3,4,2,2,3,1,2,3,2,1])  # duplicate removed.
print(s2)

s3 = {1,2,3}
print(s3)

s4 = set("Hello")
print(s4)

s5 = { 1, 2,"Harshil", True }
print(s5)

s5.add("Hirani")  
print(s5)

s5.add(3)
print(s5)

s5.update([3,4])
print(s5)

s5.remove(4)
print(s5)

s5.discard(2) # discard the value.
s5.discard(5) # no error
print(s5)

s5.pop() # Remove and returns a random element.
print(s5)

s5.clear() # Removes all elements
print(s5)

print(s5.union(s4)) # All unique element from both sets.

print(s4.intersection(s5)) #Common element.

print(s4.difference(s5))

print(s4.issubset(s5))
print(s4.issuperset(s5))
print(s4.isdisjoint({4}))

fs = frozenset([1,2,3]) # In fs not add or remove.


 