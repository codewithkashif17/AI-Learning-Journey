# Define a variable to store your name, and another variable to store your age. Then, print both variables to the console.

name = "Kashi"
age = 25
height = 5.6
is_student = True

print("\nSimple OutPut Of Variables\n")
print("Name : ", name)
print("Age : ", age)
print("Height : ", height)
print("Student : ", is_student)


# Multiple Assigment 
print("\nMultiple Assigment Of Variables\n")
x = y = z = 100
print("X : ", x)
print("Y : ", y)
print("Z : ", z)


# Multiple Variables
print("\nMultiple Variables\n")
name, age, city = "Kashi", 21, "Kohat"
print("Name : ", name)
print("Age : ", age)
print("City : ", city)


# Variable Reassignment 
print("\nVariable Reassignment\n")
x = 10
print("X : ", x)
x = 20
print("X : ", x)


# Dynamic Typing
# dynamic means that the type of a variable can change at runtime.
#  In Python, you don't need to declare the type of a variableexplicitly. 
# The interpreter infers the type based on the value assigned to it.
#  This allows for flexibility in programming, as you can reassign variables to different types without any issues.

print("\nDynamic Typing\n")
x = 10
print("X : ", x)
x = "Kashi"
print("X : ", x)
x = True
print("X : ", x)
x = 10.5
print("X : ", x)

