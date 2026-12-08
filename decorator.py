#Decorators and Callback Functions

#Decorators are used to add attributes of a class, method or object
#Callback functions are passed as an argument that can be executed later

'''
class Person:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    # Without @property, you would have to call p.full_name()
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

# Create an object
p = Person("John", "Doe")

# Access the method like a normal attribute (no parentheses!)
print(p.full_name)  # Output: John Doe
'''

class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def reading(self):
        print(f"{self.first_name} is Reading")


