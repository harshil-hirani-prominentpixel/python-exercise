class Vehicle:
    def start_engine(self):
        raise NotImplementedError("Subclasses must implement this method")

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started with key!")

class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started with button!")

car = Car()
bike = Bike()

car.start_engine()   
bike.start_engine()  