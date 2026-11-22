# Name: Raven Kristian Abarintos
# Section: IV-BSIT C
# Activity: P8
# Date: 2026-11-15

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}. I am {self.age} years old.")

class Student(Person):
    def __init__(self, name, age, course, year_level):
        super().__init__(name, age)
        self.course = course
        self.year_level = year_level

    def introduce(self):
        print(f"Student: {self.name}, age {self.age}, taking {self.course}, Year {self.year_level}.")

class Teacher(Person):
    def __init__(self, name, age, subject, employee_id):
        super().__init__(name, age)
        self.subject = subject
        self.employee_id = employee_id

    def introduce(self):
        print(f"Teacher: {self.name}, age {self.age}, teaches {self.subject}, ID {self.employee_id}.")

def main():
    print("INHERITANCE AND POLYMORPHISM")
    print("Name: Raven Kristian Abarintos | Section: IV-BSIT C")
    people = [
        Student("Raven Kristian Abarintos", 21, "BSIT", 4),
        Student("Alex Santos", 22, "BSIT", 4),
        Teacher("Maria Reyes", 35, "Python Programming", "T-001")
    ]
    for person in people:
        person.introduce()

if __name__ == "__main__":
    main()

# Student and Teacher inherit the common name and age attributes from Person.
# Both child classes call super().__init__() to initialize the parent attributes.
# Each child overrides introduce() and prints information specific to its role.
# The people list contains different object types, but the same introduce() call works for each.
# This is polymorphism because each object responds in its own way to the same method call.
