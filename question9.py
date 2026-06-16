import json


student= [
    {
        "name": "Aman",
        "age": 20,
        "city": "Bhopal",
        "course": "English",
        "marks": 85
    },
    {
        "name": "Priya",
        "age": 19,
        "city": "Indore",
        "course": "Computer",
        "marks": 68
    },
    {
        "name": "Rahul",
        "age": 21,
        "city": "Jabalpur",
        "course": "Science",
        "marks": 74
    },
    {
        "name": "Neha",
        "age": 20,
        "city": "Gwalior",
        "course": "Maths",
        "marks": 92
    }
]


print("\nStudent whose marks  are greater than 70:")
for student in student:
    if student["marks"] > 70:
        print(student)


print("\nTotal number of students:", len(student))