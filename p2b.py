students = [
    {"name": "Ali", "marks": 85},
    {"name": "Sara", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Ayesha", "marks": 78}
]

results = { student["name"]: "Pass" if student["marks"] >=50 else "Fail" 
           for student in students}

print(results)
