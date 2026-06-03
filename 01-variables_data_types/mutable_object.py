numbers = [1, 2, 3]

print(id(numbers))

numbers.append(4)

print(id(numbers))

# Will the address change? No
# Why?
# A list is a mutable object. When we call the append() method, Python doesn't create a new list, but rather modifies an existing list object in memory. The referenced list is found, and the new element is added to that object.
