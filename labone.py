
from dataclasses import dataclass, asdict


# Dataclass with suitable type hints
@dataclass
class Student:
    student_id: str
    name: str
    subjects: dict[str, float]
    study_date: str
    total_hours: float
    average_hours: float
    status: str


# Sample student records
students = [
    Student("S101", "Rahul",
            {"Python": 3.0, "Java": 2.0},
            "10-12-2026", 5.0, 2.5,
            "Moderate Study Schedule"),

    Student("S102", "Priya",
            {"Python": 5.0, "Java": 5.0},
            "10-12-2026", 10.0, 5.0,
            "Good Study Schedule"),

    Student("S103", "Arun",
            {"Python": 2.0, "Java": 1.0},
            "10-12-2026", 3.0, 1.5,
            "Increase Study Hours")
]


# First comprehension: Extract student names
student_names = [student.name for student in students]


# Second comprehension: Find students with good study schedules
good_students = [
    student.name
    for student in students
    if student.status == "Good Study Schedule"
]


# Third comprehension: Calculate total hours for each student
total_hours = [sum(student.subjects.values())
               for student in students]


# Display results
print("STUDENT NAMES:")
print(student_names)

print("\nSTUDENTS WITH GOOD STUDY SCHEDULE:")
print(good_students)

print("\nTOTAL STUDY HOURS:")
print(total_hours)


# Verify calculated totals against stored values
print("\nOUTPUT VERIFICATION:")

for student in students:
    calculated_total = sum(student.subjects.values())

    if calculated_total == student.total_hours:
        print(student.name, "- Match")
    else:
        print(student.name, "- Mismatch")


# Display dataclass as dictionary
print("\nDATACLASS OUTPUT:")
print(asdict(students[0]))
