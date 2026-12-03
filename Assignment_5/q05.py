# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 5
# Description: Write a program to read all lines of a file using the readlines() function.

filename = "readlines_demo.txt"
with open(filename, "w") as f:
    f.write("First Line\nSecond Line\nThird Line\n")

with open(filename, "r") as file:
    # readlines() returns a list of strings
    lines = file.readlines()

print("List of lines returned by readlines():", lines)
print("\nIterating over lines:")
for idx, line in enumerate(lines, 1):
    print(f"Line {idx}: {line.strip()}")
