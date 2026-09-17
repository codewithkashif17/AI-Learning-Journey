# Type Checking in Python

age = 20
name = "Kashi"
price = 99.99
active = True
nothing = None

print("Types Of Variables\n")
print(type(age))
print(type(name))
print(type(price))
print(type(active))
print(type(nothing))

# isinstance() function
"""
isinstance() do cheezen compare nahi karta ke dono same hain. Ye check karta hai:

pehla argument jis type ka object hai, kya woh doosre argument wali type ka instance hai?


Short rule:

isinstance(object, type)
                  ↑
            yahan type/class
            deni hoti hai

int, str, float, list → ye types/classes hain.
None, 10, "hello" → ye objects/values hain.
"""



print(isinstance(age, int))
print(isinstance(name, str))
print(isinstance(price, float))
print(isinstance(active, bool))
print(isinstance(nothing, type(None)))

# multiple types of isinstance

value = 17
print(isinstance(value, (int, float)))  # True, because value is an int or a float.

