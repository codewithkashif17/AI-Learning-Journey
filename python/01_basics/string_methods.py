# String Methos in PYTHON

text = "  Python Programming  "

print(text.lower())
print(text.upper())
print(text.strip())
print(text.lstrip())
print(text.rstrip())

# Search
text = "Python Programming"

print(text.find("Python"))
print(text.find("Java"))

# Replace
text = "I love Java"

new_text = text.replace("Java", "Python")

print(new_text)

# Split
text = "Python is powerful"

words = text.split()

print(words)

# Join
words = ["Python", "is", "powerful"]

sentence = " ".join(words)

print(sentence)

# Check methods
print("Python".startswith("Py"))
print("Python".endswith("on"))

print("123".isdigit())
print("abc".isalpha())
print("abc123".isalnum())