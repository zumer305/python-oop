students = [
    {"name": "Ali", "marks": 85},
    {"name": "Sara", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Ayesha", "marks": 78}
]

high_scores=[student for student in students if student["marks"] > 80] #pehla student just output ka liya use hota
print(high_scores)


names = [student["name"] for student in students if student["marks"] > 80]
print(names)