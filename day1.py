print("hello, world")
print("welcome to python programing")
print("i am a python programmer")
print("you know ,who i am") 


#variables and data types

name = "sagar"     #string
age = 20           #intiger
height = 5.10       #float
is_learning = True #boolean

print("my name:", name)
print("my age:", age)
print("my height:", height)
print("i am learning python:", is_learning)

#type of data types

print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

# input function and type casting 

name = input("enter your name: ")
age = int(input("enter your age: "))
height = float(input("enter your height: "))
is_learning = input("are you learning python? (yes/no): ")


num1 = int(input("enter first number: "))
num2 = int(input("enter second number: "))
total = num1 + num2
print(f"the sum of {num1} and {num2} is {total}")   #fstring formatting

#operators in python

a = 10
b = 5
print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} / {b} = {a/b}")
print(f"{a} % {b} = {a%b}")
print(f"{a} > {b} = {a>b}")
print(f"{a} < {b} = {a<b}")
print(f"{a} == {b} = {a==b}")

#escape sequences in python

print("hello\nworld")
print("hello\tworld")




