"""Part 2: Dictionaries as Rows
Each row is a dict: {"id": ..., "name": ..., ...}
Schema becomes explicit and safer to access.
"""

students = [
    {"id": 1, "name": "Alice", "school": "GSAS", "credits": 32},
    {"id": 2, "name": "Bob", "school": "Tandon", "credits": 28},
    {"id": 3, "name": "Carol", "school": "GSAS", "credits": 40},
    {"id": 4, "name": "Dan", "school": "CAS", "credits": 18}
]

# TODO 1: Print all student names
for i in range(len(students)):
    print(students[i]["name"])

# TODO 2: Print only GSAS students (name + credits)
for i in range(len(students)):
    if students[i]["school"] == "GSAS":
        print(students[i]["name"], students[i]["credits"])

# TODO 3: Add a new field to each row:
#   status='full-time' if credits >= 30 else 'part-time'
for i in range(len(students)):
    if students[i]["credits"] >= 30:
        students[i]["status"] = "full-time"
    else:
        students[i]["status"] = "part-time"
    
# TODO 4: Update Bob’s credits to 30 AND ensure his status updates correctly
students[1]["credits"] = 30
students[1]["status"] = "full-time"

def get_students_by_school(rows, school):
    """Return a list of rows where row['school'] == school."""
    # TODO 5: implement
    result = []
    for row in rows:
        if row["school"] == school:
            result.append(row)
    return result

# TODO 6: Call get_students_by_school(students, "GSAS") and print results
gsas_students = get_students_by_school(students, "GSAS")
for gsas_student in gsas_students:
    print(gsas_student)

print("Updated table:")
for row in students:
    print(row)
    

# Reflection (answer in a comment): We need to access data by keys.
# TODO: Why is dict-based code safer than index-based list code? It does not break if we add a new column (independent of indexes)
