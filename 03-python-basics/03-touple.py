# Immutable - can't change after creation.
# Heterogeneous - can store different data types.
# Allow duplicates

t1 = (1,2,3)
print(t1)

t2 = (1,"Harshil", 3.5, True)
print(t2)

t3 = 1,2,3
print(t3)

t4 = (5, )
print(t4)

t5 = (10,20,30,40,50,60)
print(t5[0], t5[-1], t5[1:4])

t6 = 3,4,2,2,1,2,3,4,3,3,3,3,3
print(t6.count(3))
print(t6.index(3)) # First occurrence.


