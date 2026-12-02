# Imperative programming example
n = int(input("Enter a number : "))
if n > 10:
    print("The number is greater than 10")
else:
    print("The number is less than or equal to 10") 

# functional programming example
def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"    
# Object-oriented programming example
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."