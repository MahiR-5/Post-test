###Exception handling



class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter Name Of Student: ")
    age = int(input("Enter Age Of Student: "))
    marks = int(input("Enter marks OF student: "))

    if age < 15 or age > 30:
        print ("Age is b/w 15 to 30")
    if marks < 0 or marks > 100:
        print("Marks is b/w 0 to 100")

    print("Student registered successfully")

except InvalidAgeError:
    print("InvalidAgeError:")
except InvalidMarksError:
    print("InvalidMarksError:")
