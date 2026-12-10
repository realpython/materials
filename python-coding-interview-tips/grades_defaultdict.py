from collections import defaultdict

grades = [
    ("elliot", 91),
    ("neelam", 98),
    ("bianca", 81),
    ("elliot", 88),
]

student_grades = {}
for name, grade in grades:
    if name not in student_grades:
        student_grades[name] = []
    student_grades[name].append(grade)
print(student_grades)

student_grades = defaultdict(list)
for name, grade in grades:
    student_grades[name].append(grade)
print(student_grades)

# Membership tests and .get() don't trigger the default factory.
print("james" in student_grades)
print(student_grades.get("james"))

# Accessing a missing key does, and it inserts the key.
print(student_grades["james"])
print("james" in student_grades)
