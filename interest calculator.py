class Student:

    def __init__(self, name, roll):
        self.name = name
        self.roll = roll

    def display_student(self):
        print("\nStudent Details")
        print("Name :", self.name)
        print("Roll Number :", self.roll)


class Teacher(Student):

    def display_teacher(self):
        print("\nTeacher Details")
        print("Name :", self.name)
        print("Roll Number :", self.roll)
        print("Subject : Python")


name = input("Enter Student Name : ")
roll = input("Enter Roll Number : ")

t1 = Teacher(name, roll)

t1.display_student()
t1.display_teacher()