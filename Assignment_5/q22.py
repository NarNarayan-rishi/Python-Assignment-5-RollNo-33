# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 22
# Description: Write a program to demonstrate opening a file in write mode (w).

filename = "write_mode_demo.txt"

# 'w' mode creates a new file or overwrites an existing file
file = open(filename, "w")
file.write("Demonstrating 'w' mode: writing fresh content.\n")
file.close()

print(f"File '{filename}' created and written successfully in 'w' mode.")
