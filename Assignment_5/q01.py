# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 1
# Description: Write a Python program to open an existing text file in read mode and display its contents.

# Sample setup: create sample.txt if not present
sample_file = "sample.txt"
with open(sample_file, "w") as f:
    f.write("Hello from sample file!\nWelcome to Python file handling.\nThis is for CSE 2nd Year assignment.\n")

# Opening in read mode 'r'
print("Opening and reading file contents:")
with open(sample_file, "r") as file:
    content = file.read()
    print(content)
