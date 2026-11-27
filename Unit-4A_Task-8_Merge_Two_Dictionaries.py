# Create two dictionaries
dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

# Create a copy of the first dictionary
merged = dict1.copy()

# Merge the second dictionary
merged.update(dict2)

print("First dictionary:", dict1)
print("Second dictionary:", dict2)
print("Merged dictionary:", merged)
