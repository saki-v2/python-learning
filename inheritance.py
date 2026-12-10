#INHERITANCE
#Allows a class to inherit methods and attributes from another class
#Helps with code reusability and extensibility
#class Child(parent)


##animal class
class Animal:
    def __init__(self, name):
        self.name = name 
        self.isAlive = True

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

class Mouse(Animal):
    pass

dog = Dog("Scooby")
cat = Cat("Tom")
mouse = Mouse("Jerry")

print(dog.name)
print(dog.isAlive)
dog.eat()
