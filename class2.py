rollnumber = int (input("Enter Roll Number: "))
print(rollnumber*2)

# type conversion
x = 1
print(x)
x_str = str(x)
print("my fav num is",x,".", "x=",x )
print("my fav num is"+ x_str + "." + "x= " + x_str)
print(type(x))
print(type(x_str))

# None type
x= None
print (type(x))

x = int(input("Enter the number what you want to write a table"))
y = int(input("Enter the number where's your table ending point"))
for i in range(1,y+1):
    print(x,"X",i,"=",i*x)
