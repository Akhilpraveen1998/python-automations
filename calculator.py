def add_number(a, b):
    return a + b


def subtract_number(a, b):
    return a - b  

def multiply_number(a, b):
    return a * b

def divide_number(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def modulo_number(a, b):
    if b == 0:
        raise ValueError("Cannot modulo by zero")
    return a % b


def main():
    print("Welcome to the simple calculator!")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Modulo")

    choice = input("Enter choice (1/2/3/4/5): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"The result is: {add_number(num1, num2)}")
    elif choice == '2':
        print(f"The result is: {subtract_number(num1, num2)}")
    elif choice == '3':
        print(f"The result is: {multiply_number(num1, num2)}")
    elif choice == '4':
        try:
            print(f"The result is: {divide_number(num1, num2)}")
        except ValueError as e:
            print(e)
    elif choice == '5':
        try:
            print(f"The result is: {modulo_number(num1, num2)}")
        except ValueError as e:
            print(e)
    else:
        print("Invalid input")



main()