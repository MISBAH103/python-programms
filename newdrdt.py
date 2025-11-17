print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
choice = int(input("Enter choice (1/2/3/4): "))
x = int(input("Enter your first Num:"))
y = int(input("Enter your Second Num:"))

if choice == 1:
    print("Your answere is",x+y)
elif choice == 2:
    print("Your answere is",x-y)
elif choice == 3:
    print("Your answere is",x*y)
elif choice == 4:
    print("Your answere is",x/y)
else:
    print("please choose correct choice.....")