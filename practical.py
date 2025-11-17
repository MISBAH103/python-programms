print("What do you want to learn:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Select the menu: "))

if choice == 1:
    print("Addition is the mathematical operation of combining two or more numbers to get a total or sum. It is represented by the plus sign (+).")
    print("Example:")
    x = int(input("Enter any integer number: "))
    y = int(input("Enter any integer number: "))
    print(x + y)
elif choice == 2:
    print("Subtraction is a mathematical operation in which one number (the subtrahend) is taken away from another number to find the difference. It is typically denoted using the minus sign (-).")
    print("Example:")
    x = int(input("Enter the first number: "))
    y = int(input("Enter any integer number: "))
    print(x - y)
elif choice == 3:
    print("Multiplication is a mathematical operation in which a number (called the multiplier) is added to itself a certain number of times, as determined by another number (called the multiplicand).")
    print("Example:")
    x = int(input("Enter the first number: "))
    y = int(input("Enter any integer number: "))
    print(x * y)
elif choice == 4:
    print("Division is a mathematical operation where one number (the dividend) is divided by another number (the divisor) to find the quotient.")
    print("Example:")
    x = int(input("Enter the first number: "))
    y = int(input("Enter any integer number: "))
    print(x / y)
else:
    print("Choose a valid number.")
