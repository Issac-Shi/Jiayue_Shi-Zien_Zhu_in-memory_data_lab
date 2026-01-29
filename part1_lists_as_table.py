"""Part 1: Lists as Tables
Each row is a list: [id, name, school, credits]
Schema is implicit — your code depends on correct indexes.
"""

students = [
    [1, "Alice", "GSAS", 32],
    [2, "Bob", "Tandon", 28],
    [3, "Carol", "GSAS", 40],
    [4, "Dan", "CAS", 18]
]
# columns: [id, name, school, credits]

# TODO 1: Print all student names (one per line)
for i in range(4):
    print(students[i][1])

# TODO 2: Print only the students in GSAS (id and name)
for i in range(4):
    if students[i][2] == "GSAS":
        print(students[i][0], students[i][1])

# TODO 3: Print students with credits > 30 (name and credits)
for i in range(4):
    if students[i][3] > 30:
        print(students[i][1], students[i][3])

# TODO 4: Insert a new student row for: id=5, name='Eve', school='CAS', credits=22
students.append([5, "Eve", "CAS", 22])

# TODO 5: Update Bob’s credits to 30
students[1][3] = 30

print("Updated table:")
for row in students:
    print(row)
    
# Reflection (answer in a comment): We can access data by indexes.
# TODO: What breaks if we insert a new column at position 2? The indexes used in the code would no longer correspond to the correct data fields.