#day 2: conditionals
#----conditionals----


# Basic if statement 
age = 20
if age >= 18:
    print("your are an adult")     

# if else statement
age = 20
if age >= 18:                          # if condition is true,this runs
    print("your are an adult")     
else:                                 # runs when condition is false
    print("you are a minor")


num = int(input("enter your number: "))
if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")



#if elif else statement

    marks = int(input("enter you marks: "))
    if marks >= 80:                              #check  first condition
        print("grade:A+")
    elif marks >= 60:                            #chek only if first condition id false
        print("grade:A")
    elif marks >= 30:                            #check only if first and second condition is false
        print("grade:B")
    else:                                        #runs when all conditions are false
        print("grade:Fail")

#nested if else statement in python 

age = 25
id_has = True
learning_python = False

if age >= 18:                                    #outer condition 
    if id_has == True:                           #inner condition(nested if)
        print ("entery allowed")
    else:
        print("id required")
else:
    print("entry not allwoed")



# logical operators and,or,not

if age >= 18 and id_has == True:             #and = both condition must be true
    print("entry allowed")
else:
    print("not allowed")


if age >= 18 or id_has == True:             #or = at least one condition true is enough
    print("allowed")
else:
    print("not allowed")

if not learning_python:                     #not = filips the value(true<_>false)
    print(" i am not learning python")



age = 25
income = 50000

if age >= 18 and income >= 20000:
    print("Eligible for loan")

if age < 18 or income < 10000:
    print("Not eligible")

is_raining = False
if not is_raining:
    print("Go outside")

# chained comparison operators

age= 25                                              #chained comparison = range check in both directions
if 18 <= age <= 60:
    print("working age")

# truthy and falsy values 

name = ""
if name:                                           # empty strin/0/none = falsy,everything else = truthy
    print("name is sagar")
else:
    print("name is empty")


#ternary expression

age = 20
status = "adult" if age >= 18 else "minor"        #ternary = one line if else statement
print(status)

# in/not in operator

fruits = ["apple", "banana", "mango"]
if "banana" in fruits:                           #in = checks if value exists in the list
    print("found banana")

if "grapes" not in fruits:                      #not in = checks if value does not exists in the list
    print("grapes not in the list")




