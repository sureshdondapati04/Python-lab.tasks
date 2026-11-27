# Create a sample dictionary
student = {
    "name": "Ravi",
    "age": 18,
    "course": "B.Tech"
}

# Display all keys
print("Keys:", student.keys())

# Display all values
print("Values:", student.values())

# Display all key-value pairs
print("Items:", student.items())

# Get the value of a key
print("Name:", student.get("name"))

# Update the dictionary
student.update({"age": 19, "city": "Vijayawada"})
print("After update:", student)

# Remove a key-value pair
student.pop("course")
print("After pop:", student)
