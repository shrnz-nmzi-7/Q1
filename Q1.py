import sys
sys.stdout.reconfigure(encoding='utf-8')

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 20:
            self.grades.append(grade)
        else:
            print("Invalid grade! Grade must be between 0 and 20.")

    def calculate_average(self):
        if len(self.grades) == 0:
            return None
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        average = self.calculate_average()

        if average is None:
            average_text = "No grades available"
        else:
            average_text = f"{average:.2f}"

        return (
            f"Name: {self.name}, "
            f"Student ID: {self.student_id}, "
            f"Average: {average_text}"
        )

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        avg1 = self.calculate_average()
        avg2 = other.calculate_average()

        if avg1 is None or avg2 is None:
            return False

        return avg1 == avg2

student1 = Student("Ali", 1001)
student2 = Student("Sara", 1002)

student1.add_grade(18)
student1.add_grade(16)
student1.add_grade(14)

student2.add_grade(15)
student2.add_grade(16)
student2.add_grade(17)

print(student1)
print(student2)

print("Are the two students equal?", student1 == student2)
