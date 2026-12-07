students = [
    {
        "student_name": "jaspreeth bumrah",
        "student_id": "S001",
        "marks": {
            "NLP_marks": 85,
            "maths_marks": 90,
            "english_marks": 78,
            "ML_marks": 88,
            "IDS_marks": 92
        }
    },
    {
        "student_name": "bhuvaneshwar kumar",
        "student_id": "S002",
        "marks": {
            "NLP_marks": 92,
            "maths_marks": 86,
            "english_marks": 89,
            "ML_marks": 95,
            "IDS_marks": 90
        }
    },
    {
        "student_name": "sachin tendulkar",
        "student_id": "S003",
        "marks": {
            "NLP_marks": 65,
            "maths_marks": 72,
            "english_marks": 68,
            "ML_marks": 74,
            "IDS_marks": 61
        }
    },
    {
        "student_name": "KL Rahul",
        "student_id": "S004",
        "marks": {
            "NLP_marks": 95,
            "maths_marks": 92,
            "english_marks": 88,
            "ML_marks": 96,
            "IDS_marks": 94
        }
    },
    {
        "student_name": "DDP",
        "student_id": "S005",
        "marks": {
            "NLP_marks": 45,
            "maths_marks": 55,
            "english_marks": 38,
            "ML_marks": 52,
            "IDS_marks": 48
        }
    },
    {
        "student_name": "rajat patidhar",
        "student_id": "S006",
        "marks": {
            "NLP_marks": 88,
            "maths_marks": 91,
            "english_marks": 84,
            "ML_marks": 87,
            "IDS_marks": 90
        }
    },
    {
        "student_name": "dhoni",
        "student_id": "S007",
        "marks": {
            "NLP_marks": 28,
            "maths_marks": 35,
            "english_marks": 42,
            "ML_marks": 32,
            "IDS_marks": 25
        }
    },
    {
        "student_name": "gill",
        "student_id": "S008",
        "marks": {
            "NLP_marks": 58,
            "maths_marks": 65,
            "english_marks": 72,
            "ML_marks": 55,
            "IDS_marks": 68
        }
    },
    {
        "student_name": "rohit sharma",
        "student_id": "S009",
        "marks": {
            "NLP_marks": 35,
            "maths_marks": 48,
            "english_marks": 55,
            "ML_marks": 32,
            "IDS_marks": 38
        }
    },
    {
        "student_name": "virat kohli",
        "student_id": "S010",
        "marks": {
            "NLP_marks": 100,
            "maths_marks": 100,
            "english_marks": 100,
            "ML_marks": 100,
            "IDS_marks": 100
        }
    }
]
total_class_marks = 0
highest_student = None
for student in students:
    total = sum(student["marks"].values())
    average = total / len(student["marks"])
    print(average)
    student["total"] = total
    student["average"] = average
    if min(student["marks"].values()) < 40:
        student["result"] = "Fail"
    else:
        student["result"] = "Pass"

    if average >= 90:
        student["grade"] = "A"
    elif average >= 75:
        student["grade"] = "B"
    elif average >= 60:
        student["grade"] = "C"
    elif average >= 40:
        student["grade"] = "D"
    else:
        student["grade"] = "Fail"

    total_class_marks += total

    if highest_student is None or total > highest_student["total"]:
        highest_student = student

class_average = total_class_marks / (len(students) * 5)
print("STUDENT PERFORMANCE REPORT")
for student in students:
    print("\nName:", student["student_name"])
    print("Student ID:", student["student_id"])
    print("Total Marks:", student["total"])
    print("Average:", student["average"])
    print("Result:", student["result"])
    print("Grade:", student["grade"])
print("\nTopper:")
print(highest_student["student_name"], "-", highest_student["total"])
print("\nfailed students:")
for student in students:
    if min(student["marks"].values()) < 40:
        print(student["student_name"])
print("\nOverall Class Average:", class_average)
print("\nStudents Above Class Average:")
for student in students:
    if student["average"] > class_average:
        print(student["student_name"], "-", student["average"])
