##school systemm

class Person:
    def walk(self):
        print("human is walking")
    def talk(self):
        print("human is talking")
        
class Teacher(Person):
    def teach(self, Person):
        print("teacher is teaching")
        
class student(Person):
    def study(self):
        print("Student is studying")
        
#object
t=Teacher()
s=student()

t.walk()
t.talk()
t.teach()

s.walk()
s.talk()
s.study()