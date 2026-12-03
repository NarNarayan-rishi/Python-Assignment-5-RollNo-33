# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 12
# Description: Write a program to write five student names into a text file.

filename = "students.txt"
students = ["Dhruv Gupta", "Aman Sharma", "Rohan Verma", "Sneha Patel", "Pooja Singh"]

with open(filename, "w") as file:
    for student in students:
        file.write(student + "\n")

print(f"Written {len(students)} student names to '{filename}'.")
