#ABSTRACT CLASS
#A class that cannot be instanciated on its own; meant to be subclassed
#1. prevents instantiation of the class itself
#2. Requires children to use inherited abstract methods

from abc import ABC, abstractmethod #helper class

class Vehicle(ABC):


    @abstractmethod
    def go(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):
    def go(self):
        print("You drive the Car")

    def stop(self):
        print("You stopped the car")

class Motorcycle(Vehicle):
    def go(self):
        print("You drive the motorcycle")

    def stop(self):
        print("You stopped the motorcycle")

class Boat(Vehicle):
    def go(self):
        print("You are sailing the Boat")

    def stop(self):
        print("You anchor the Boat")
    

car = Car()
motorcycle = Motorcycle()
boat = Boat()

car.go()          # You drive the Car
car.stop()        # You stopped the car

motorcycle.go()   # You drive the motorcycle
boat.stop()       # You anchor the Boat