class Person:
    def __init__(self, age):
        self._age = age

    def get_age(self):
        return self._age

    def set_age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative.")
        self._age = value

# Usage
user = Person(25)
user.set_age(30)
print(user.get_age())    # Output: 30
