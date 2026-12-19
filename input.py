name = input("Enter your name: ")
age = input("Enter your age: ")
print("hello " + name + "! you are " + age)


#Agar age se calculation karni hai, toh pehle number mein badalna padega.
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("hello " + name + "! you are " + str(age))
print("next year you will be", age + 1)

# fstring 
name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"hello {name}! you are {age}")