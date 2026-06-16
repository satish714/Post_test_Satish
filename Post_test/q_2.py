class Person:
    def walk(self):
        print("Person is walking")

    def talk(self):
        print("Person is talking")


class Teacher(Person):
    def teach(self):
        print("Teacher is teaching")


class Student(Person):
    def study(self):
        print("Student is studying")


t = Teacher()
t.walk()
t.talk()
t.teach()

s = Student()
s.walk()
s.talk()
s.study()