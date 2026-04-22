#3-m
class StudentGrade:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def check_pass(self):
        if self.grade > 60:
            print("Ali o'tdi")
        else:
            print("ali yiqildi")


u1 = StudentGrade("Ali", 67)
u1.check_pass()
