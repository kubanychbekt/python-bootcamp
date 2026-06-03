x = 10

print(id(x))

x += 1

print(id(x))

# Will the addresses be the same? No
# Why?
# Because Python creates a new object when we add 1 to 10. And the variable x refers to the object 11.
