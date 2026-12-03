# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 23
# Description: Write a program to demonstrate opening a file in append mode (a).

filename = "append_mode_demo.txt"

# First write
with open(filename, "w") as f:
    f.write("First line.\n")

# Now append
file = open(filename, "a")
file.write("Second line added in 'a' mode.\n")
file.close()

print(f"Content appended to '{filename}' in 'a' mode.")
with open(filename, "r") as f:
    print(f.read())
