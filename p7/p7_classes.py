# Name: Raven Kristian Abarintos
# Section: IV-BSIT C
# Activity: P7
# Date: 2026-11-15

class Subject:
    def __init__(self, subject_name, subject_code):
        self.subject_name = subject_name
        self.subject_code = subject_code

    def display(self):
        return f"{self.subject_code} - {self.subject_name}"

class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            print("Invalid grade. Grade must be from 0 to 100.")
            return False
        self.__grade = float(grade)
        return True

    def update_information(self, name=None, course=None, grade=None):
        if name: self.name = name
        if course: self.course = course
        if grade is not None: self.set_grade(grade)

    def display(self):
        print(f"ID: {self.student_id} | Name: {self.name} | Course: {self.course} | Grade: {self.get_grade():.2f}")

class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(f"\nSection: {self.section_name} | Subject: {self.subject.display()}")
        for student in self.students:
            student.display()

def main():
    print("STUDENT MANAGEMENT SYSTEM")
    print("Name: Raven Kristian Abarintos | Section: IV-BSIT C")
    subject = Subject("Python Programming", "ELEC4")
    section = Section("IV-BSIT C", subject)
    section.add_student(Student("2026-001", "Raven Kristian Abarintos", "BSIT", 89))
    section.add_student(Student("2026-002", "Alex Santos", "BSIT", 85))
    section.add_student(Student("2026-003", "Jamie Cruz", "BSIT", 92))
    print("\nUpdating Alex Santos's grade to 90.")
    section.students[1].update_information(grade=90)
    print("Attempting invalid grade of 120.")
    section.students[1].set_grade(120)
    section.list_students()

if __name__ == "__main__":
    main()
