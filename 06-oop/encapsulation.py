class Person:
    def __init__(self, name, age):
        self.__name = name 
        self.__age = age

    def get_name(self):
        return self.__name

person1 = Person("Harshil", 22)
print(person1.get_name()) 
