# Create a dictionary with student names and their marks
students = {
    "Vaishnavi": 95,
    "Aman": 88,
    "Riya": 91,
    "Karan": 76,
    "Neha": 84
}

# Ask the user to enter a student's name
name = input("Enter the student's name: ")

# Retrieve and display the marks
if name in students:
    print(f"{name}'s marks are: {students[name]}")
else:
    print("Student not found.")