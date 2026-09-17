# Object Identity in PYTHON

# Ye ek very important deep concept hai.

a = 10
b = 10

print(a == b)
print(a is b)

"""
==:

values compare karta hai.

is:

object identity compare karta hai.
"""

id()
a = 100
b = 100

print(id(a))
print(id(b))

"""
id() function
id() object ki identity represent karta hai.

Important
Ye assume mat karna:
"""
a == b

# means:

a is b

#Dono different concepts hain.