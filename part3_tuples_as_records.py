"""Part 3: Tuples as Records
A tuple is immutable. In databases, 'tuple' can also mean a row/record.
"""

students = [
    (1, "Alice", "GSAS", 32),
    (2, "Bob", "Tandon", 28),
    (3, "Carol", "GSAS", 40)
]
# columns: (id, name, school, credits)

# TODO 1: Print the name for each record
for i in range(len(students)):
    print(students[i][1])

# TODO 2: Try to change Bob’s credits directly (observe the error)
# students[1][3] = 30 "tuple' object does not support item assignment"

# TODO 3: Create a new tuple for Bob with credits=30 and replace the old record in the list
students[1] = (students[1][0], students[1][1], students[1][2], 30)

print("Updated table:")
for row in students:
    print(row)

# Reflection (answer in a comment): Tuples cannot be changed after creation.
# TODO: Why might immutability be good for data integrity? because it prevents accidental changes to records, ensuring that data remains consistent and reliable once created.
