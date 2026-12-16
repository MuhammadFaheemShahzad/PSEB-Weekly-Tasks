
class Student:
    def __init__(self, name, course, semester):
        self.name = name
        self.course = course
        self.semester = semester

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"Semester: {self.semester}")


student1 = Student("Fahim", "BS Computer Science", 8)
student2 = Student("Ahmed", "Web Engineering", 1)

student1.show_details()
print()
student2.show_details()