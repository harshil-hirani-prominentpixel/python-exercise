class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, I am {self.name}")

class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name) 
        self.student_id = student_id

student1 = Student("Harshil", 18)
student1.greet() 

print(student1.student_id) 
