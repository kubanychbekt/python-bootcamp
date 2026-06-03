a = 100
b = 100

print(a is b)  # True

a = 1000
b = 1000

print(a is b)  # True


# Why?
"""
Python pre-creates and caches integer objects in the range -5 to 256.

When variables are assigned the same integer value from this range,
they usually refer to the same cached object in memory.

For larger integers, Python may create separate objects,
so using 'is' for numeric value comparison is unreliable.

Use '==' to compare values and 'is' only to compare object identity.
"""
