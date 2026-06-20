class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("\n===== PERSON DETAILS =====")
        print(f"Name : {self.name}")
        print(f"Age  : {self.age}")


class Student(Person):
    def __init__(self, name, age, student_id, course, marks):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        grades = {
            90: "A",
            80: "B",
            70: "C",
            50: "D"
        }

        for mark, grade in grades.items():
            if self.marks >= mark:
                return grade
        return "F"

    def display_student(self):
        self.display_info()
        print("\n===== STUDENT DETAILS =====")
        print(f"Student ID : {self.student_id}")
        print(f"Course     : {self.course}")
        print(f"Marks      : {self.marks}")
        print(f"Grade      : {self.calculate_grade()}")


class GraduateStudent(Student):
    def __init__(self, name, age, student_id, course, marks, research_topic):
        super().__init__(name, age, student_id, course, marks)
        self.research_topic = research_topic

    def display_research(self):
        self.display_student()
        print("\n===== RESEARCH DETAILS =====")
        print(f"Research Topic : {self.research_topic}")


student1 = Student(
    "Ali Khan",
    20,
    "123807219",
    "Computer Science",
    85
)

grad1 = GraduateStudent(
    "Ahmed Raza",
    24,
    "G20241001",
    "Software Engineering",
    92,
    "Artificial Intelligence in Education"
)

student1.display_student()

print("\n" + "=" * 40)

grad1.display_research()