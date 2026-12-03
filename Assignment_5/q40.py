# Student Name: Dhruv Gupta
# Roll Number: 25000101033
# Branch: CSE (2nd Year)
# Assignment: 5, Question: 40
# Description: Write a program to merge the contents of two text files into a third file.

file1 = "file1.txt"
file2 = "file2.txt"
merged_file = "merged.txt"

with open(file1, "w") as f:
    f.write("Part 1: Header and introductory text.\n")
with open(file2, "w") as f:
    f.write("Part 2: Conclusion and summary notes.\n")

# Merging both files into merged.txt
with open(merged_file, "w") as out:
    with open(file1, "r") as f1:
        out.write(f1.read())
    with open(file2, "r") as f2:
        out.write(f2.read())

print(f"Merged '{file1}' and '{file2}' into '{merged_file}'.")
with open(merged_file, "r") as f:
    print(f.read())
