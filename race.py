a = []
while True:
    print("Todo list App")
    print("1 - Add Task")
    print("2 - Remove Task")
    choose = int(input("choose 1 or 2:"))
    if choose == 1:
        add = input("Enter a task:")
        a.append(add)
        print(a)
    elif choose == 2:
        remove = input("Remove a task:")
        a.remove(remove)
    print(a)
else:
    print(a)
    