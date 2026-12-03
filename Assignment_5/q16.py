# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 16
# Description: Write a program to demonstrate the difference between write mode and append mode.

filename = "mode_demo.txt"

# Write mode ('w') overwrites the existing file
with open(filename, "w") as f:
    f.write("Line written in 'w' mode.\n")

print("After 'w' mode:")
with open(filename, "r") as f:
    print(f.read().strip())

# Overwriting again with 'w'
with open(filename, "w") as f:
    f.write("New line in 'w' mode (overwrote previous content!).\n")

print("\nAfter second 'w' mode:")
with open(filename, "r") as f:
    print(f.read().strip())

# Append mode ('a') adds to the end without deleting
with open(filename, "a") as f:
    f.write("Line appended in 'a' mode (preserved previous content).\n")

print("\nAfter 'a' mode:")
with open(filename, "r") as f:
    print(f.read())
