# Create a nested dictionary
students = {
    1: {"name": "Ravi", "marks": 85},
    2: {"name": "Sita", "marks": 90},
    3: {"name": "Ram", "marks": 78}
}

# Print student names and marks
for student in students.values():
    print("Name:", student["name"])
    print("Marks:", student["marks"])
  
