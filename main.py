from student_module import Student, GraduateStudent


def separator(title):
    print("\n" + "=" * 50)
    print(f"{title:^50}")
    print("=" * 50)


def main():
    s1 = Student(
        "Ali",
        20,
        "S101",
        "Computer Science",
        85
    )

    separator("STUDENT INFORMATION")
    s1.display_student()

    g1 = GraduateStudent(
        "Sara",
        25,
        "G201",
        "Artificial Intelligence",
        90,
        "Machine Learning"
    )

    separator("GRADUATE STUDENT INFORMATION")
    g1.display_research()


if __name__ == "__main__":
    main()