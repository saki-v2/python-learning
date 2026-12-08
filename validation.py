#input validation
#Name = string only letters
#Age = int only a posittive number 




def validate_name(name):
    if not name:
        raise ValueError("Name cannot be empty.")
    if not name.isalpha():
        raise ValueError("Name can only be letters.")
    else:
        print(f"Welcome {name}")


def validate_age(age, name):
    try:
        age = int(age)
    except ValueError:
        raise ValueError("Age must be an integer.")
    if age <=0:
        raise ValueError("Age must be a positive integer.")
    else:
        print(f"{name} is {age} years old.")
        return age

try:
    name = input("Enter your name: ")
    validate_name(name)

    age = input("Enter your age: ")
    validate_age(age, name)

    with open("users.txt", "a") as file:
        file.write(f"Name : {name}, Age : {age}\n")

    print("Data successfully saved.")

except ValueError as error:
    print(f"Error : {error}")

