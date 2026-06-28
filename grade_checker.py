def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def check_result(marks):
    for mark in marks:
        if mark < 35:
            return "Fail"
    return "Pass"


def student_report():
    name = input("Enter Student Name: ")

    marks = []

    print("\nEnter marks for 5 subjects")

    for i in range(1, 6):
        mark = int(input(f"Subject {i}: "))
        marks.append(mark)

    total = sum(marks)
    average = total / 5
    grade = calculate_grade(average)
    result = check_result(marks)

    print("\n========== STUDENT REPORT ==========")
    print("Student Name :", name)
    print("Marks        :", marks)
    print("Total        :", total)
    print("Average      :", round(average, 2))
    print("Grade        :", grade)
    print("Result       :", result)
    print("====================================\n")


while True:
    student_report()

    choice = input("Do you want to check another student? (yes/no): ").lower()

    if choice != "yes":
        print("\nThank you for using Student Grade Checker!")
        break