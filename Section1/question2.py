## Q2. Create Abstract class Vehicle with: (4 Marks)
# • Abstract methods: start(), stop(), fuel_type()
# Create 3 child classes:
# • Car fi 'Car started' / 'Petrol'
# • Bike fi 'Bike started' / 'Petrol'
# • Tesla fi 'Tesla started' / 'Electric'
# Create objects and call all methods.

from abc import ABC , abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def stop(self):
        pass
    
    @abstractmethod
    def fuel_type(self):
        pass
    
class Car(Vehicle):
        def start(self):
            print("Car started")
            
        def stop(self):
            print("Car stoped")
            
        def fuel_type(self):
            print("Petrol")
            
class Bike(Vehicle):
        def start(self):
            print("Bike started")
        def stop(self):
            print("Bike Stoped")
        def fuel_type(self):
            print("Petrol")
class Tesla(Vehicle):
        def start(self):
            print("Tesla started")
        def stop(self):
            print("Tesla Stoped")
        def fuel_type(self):
            print("Electric")
            
car = Car()
car.start()
car.fuel_type()
car.start
print()

bike = Bike()
bike.start()
bike.fuel_type()
bike.stop()
print()

tesla = Tesla()
tesla.start()
tesla.fuel_type()
tesla.stop()