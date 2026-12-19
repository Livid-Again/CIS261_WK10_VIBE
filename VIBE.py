# Laurence Lafuente
# CIS261
# WK10 VIBE Coding

import math


FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_name=FILE_NAME):
    students = []
    try:
        with open(file_name, "r", encoding="utf-8") as student_file:
            for line_number, line in enumerate(student_file, start=1):
                if not line.strip():
                    continue
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}: expected 7 fields.")
                    continue

                name, student_id = fields[0].strip(), fields[1].strip()
                try:
                    test1, test2, test3 = map(float, fields[2:5])
                    stored_average = float(fields[5])
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}: scores must be numbers.")
                    continue

                scores = (test1, test2, test3)
                if (
                    not name
                    or not student_id
                    or any(not math.isfinite(score) or not 0 <= score <= 100 for score in scores)
                    or not math.isfinite(stored_average)
                    or fields[6].strip() not in {"A", "B", "C", "D", "F"}
                ):
                    print(f"Skipping invalid record on line {line_number}: invalid student data.")
                    continue

                average = calculate_average(*scores)
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        print(f"No saved records found in {file_name}; starting with an empty list.")
    except OSError as error:
        print(f"Could not load student records from {file_name}: {error}")
    else:
        print(f"Loaded {len(students)} student record(s) from {file_name}.")
    return students


def save_students(students, file_name=FILE_NAME):
    try:
        with open(file_name, "w", encoding="utf-8") as student_file:
            for student in students:
                student_file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save student records to {file_name}: {error}")
        return False
    print(f"Saved {len(students)} student record(s) to {file_name}.")
    return True


def prompt_score(test_number):
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if not math.isfinite(score) or not 0 <= score <= 100:
            print("Score must be between 0 and 100.")
            continue
        return score


def add_student(students):
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    if not name or not student_id:
        print("Name and student ID cannot be blank.")
        return
    if "|" in name or "|" in student_id:
        print("Name and student ID cannot contain the | character.")
        return

    scores = tuple(prompt_score(test_number) for test_number in range(1, 4))
    average = calculate_average(*scores)
    students.append(
        {
            "name": name,
            "id": student_id,
            "test1": scores[0],
            "test2": scores[1],
            "test3": scores[2],
            "average": average,
            "grade": calculate_grade(average),
        }
    )
    print(f"Added {name} with an average of {average:.2f} ({calculate_grade(average)}).")


def display_students(students):
    if not students:
        print("No student records to display.")
        return

    print(
        f"{'Name':<22} {'Student ID':<14} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>6}"
    )
    print("-" * 81)
    for student in students:
        print(
            f"{student['name']:<22.22} {student['id']:<14.14} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>9.2f} "
            f"{student['grade']:>6}"
        )


def display_statistics(students):
    if not students:
        print("No student records available for class statistics.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['name']} - {highest['average']:.2f}")
    print(f"Lowest average:  {lowest['name']} - {lowest['average']:.2f}")
    print(f"Class average:   {class_average:.2f}")


def search_students(students):
    search_name = input("Enter a name to search for: ").strip().casefold()
    matches = [
        student for student in students if search_name in student["name"].casefold()
    ]
    if not matches:
        print("No students matched that name.")
        return
    display_students(matches)


def main(file_name=FILE_NAME):
    students = load_students(file_name)
    while True:
        try:
            print("\nStudent Grade Manager")
            print("1. Add a student")
            print("2. Display all students")
            print("3. Display class statistics")
            print("4. Search by name")
            print("5. Save records")
            print("Type ESC to save and exit.")
            choice = input("Select an option: ")

            if choice == "\x1b" or choice.strip().casefold() == "esc":
                save_students(students, file_name)
                print("Goodbye.")
                return
            choice = choice.strip()
            if choice == "1":
                add_student(students)
            elif choice == "2":
                display_students(students)
            elif choice == "3":
                display_statistics(students)
            elif choice == "4":
                search_students(students)
            elif choice == "5":
                save_students(students, file_name)
            else:
                print("Please choose 1-5 or type ESC to exit.")
        except EOFError:
            print("\nInput ended; saving records before exit.")
            save_students(students, file_name)
            return


if __name__ == "__main__":
    main()
