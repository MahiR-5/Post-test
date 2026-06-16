student = {"Rahul", "Tina", "Sneha", "Rohan", "Aman", "Tina"}

print(student)

student.add("Amit")
student.add("Neha")
print(student)

marks={ 
    "Rahul": 58,
    "Tina":74,
    "Sneha":78,
    "Rohan":85,
}
for name, score in marks.items():
    if score>=75:
        print(name,"Distinction")
        
    elif score>=60:
        print(name, "pass")
    else:
        print(name, "fail")
        