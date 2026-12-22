def square(x):
    return x ** 2
def cube(x):
    return x ** 3
def add(x, y):
    return x + y   
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y
x = int(input("enter value of x: "))
y = int(input("enter value of y: "))
print(square(x))
print(cube(x))
print(add(x, y))
print(subtract(x, y))
print(multiply(x, y))
print(divide(x, y))
