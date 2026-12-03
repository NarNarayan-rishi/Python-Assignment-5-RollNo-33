# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 18
# Description: Write a program to write student details such as name, roll number and marks into a file.

filename = "student_record.txt"

name = "Dhruv Gupta"
roll_no = "25000101033"
branch = "CSE 2nd Year"
marks = 92.5

with open(filename, "w") as f:
    f.write("=== STUDENT RECORD ===\n")
    f.write(f"Name    : {name}\n")
    f.write(f"Roll No : {roll_no}\n")
    f.write(f"Branch  : {branch}\n")
    f.write(f"Marks   : {marks}\n")

print(f"Student details saved to '{filename}'.")
with open(filename, "r") as f:
    print(f.read())
