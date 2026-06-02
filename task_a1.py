# starter_data.py — use this data in your solution

students = [
    {'name': 'Priya Sharma', 'score': 82, 'language': 'Python', 'submitted': True},
    {'name': 'Rahul Verma', 'score': 91, 'language': 'Java', 'submitted': True},
    {'name': 'Ananya Singh', 'score': 67, 'language': 'Python', 'submitted': True},
    {'name': 'Karan Mehta', 'score': 45, 'language': 'Java', 'submitted': False},
    {'name': 'Deepa Nair', 'score': 88, 'language': 'Python', 'submitted': True},
    {'name': 'Arjun Patel', 'score': 73, 'language': 'Java', 'submitted': True},
    {'name': 'Sneha Joshi', 'score': 55, 'language': 'Python', 'submitted': False},
    {'name': 'Vikram Rao', 'score': 95, 'language': 'Java', 'submitted': True},
    {'name': 'Meera Krishnan', 'score': 79, 'language': 'Python', 'submitted': True},
    {'name': 'Rohan Gupta', 'score': 62, 'language': 'Java', 'submitted': True},
]

print("--- Students who submitted and scored above 70 (sorted by score) ---")

filtered = sorted(
    [s for s in students if s["submitted"] and s["score"] > 70],
    key=lambda x: x["score"],
    reverse=True
)

for student in filtered:
    print(f"{student['name']}: {student['score']}")

print("\n--- Average scores by language ---")

python_scores = [s["score"] for s in students if s["language"] == "Python"]
java_scores = [s["score"] for s in students if s["language"] == "Java"]

print(f"Python average: {sum(python_scores)/len(python_scores):.1f}")
print(f"Java average: {sum(java_scores)/len(java_scores):.1f}")

print("\n--- Highest scorer who did not submit ---")

not_submitted = max(
    [s for s in students if not s["submitted"]],
    key=lambda x: x["score"]
)

print(f"{not_submitted['name']}: {not_submitted['score']}")

print("\n--- Submitted students with grades ---")

submitted_students = []

for student in students:
    if student["submitted"]:
        new_student = student.copy()

        if student["score"] >= 85:
            grade = "A"
        elif student["score"] >= 70:
            grade = "B"
        else:
            grade = "C"

        new_student["grade"] = grade
        submitted_students.append(new_student)

for student in submitted_students:
    print(student)

print("\n--- Grade distribution ---")

grade_count = {"A": 0, "B": 0, "C": 0}

for student in submitted_students:
    grade_count[student["grade"]] += 1

for grade, count in grade_count.items():
    print(f"Grade {grade}: {count}")