# Create a list of student dictionaries
students = [
    {"name": "Ravi", "marks": 85},
    {"name": "Sita", "marks": 95},
    {"name": "Ram", "marks": 75}
]

# Sort in ascending order
ascending = sorted(students, key=lambda x: x["marks"])

# Sort in descending order
descending = sorted(students, key=lambda x: x["marks"], reverse=True)

print("Ascending order:")
for student in ascending:
    print(student)

print("Descending order:")
for student in descending:
    print(student)
  
