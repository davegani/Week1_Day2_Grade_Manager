 
# =====================================
# STUDENT GRADE MANAGER
# WEEK 1 - DAY 2 ASSIGNMENT
# =====================================

# Create an empty list to store students
students = []


# FUNCTION 1: Calculate Student Grade
def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# FUNCTION 2: Add Student Details
def add_student():

    print("\n--- ADD NEW STUDENT ---")

    name = input("Enter student name: ").strip()

    if name == "":
        print("Student name cannot be empty!")
        return

    try:

        mark = float(input("Enter student mark: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            return

        grade = get_grade(mark)

        student = {
            "name": name,
            "mark": mark,
            "grade": grade
        }

        students.append(student)

        print("\nStudent added successfully!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


# FUNCTION 3: Display Student Results
def show_results():

    if len(students) == 0:
        print("\nNo student records found!")
        return

    print("\n")
    print("=" * 40)
    print("           STUDENT RESULTS")
    print("=" * 40)

    # Display table headings
    print(f"{'Name':<12}{'Mark':<10}{'Grade'}")

    print("-" * 40)

    # Display every student's details
    for student in students:

        print(
            f"{student['name']:<12}"
            f"{student['mark']:<10g}"
            f"{student['grade']}"
        )

    print("-" * 40)

    # Calculate average, highest and lowest marks
    marks = []

    for student in students:
        marks.append(student["mark"])

    average = sum(marks) / len(marks)

    highest = max(marks)

    lowest = min(marks)

    # Display final statistics
    print(f"Average: {average:.1f}")
    print(f"Highest: {highest:g}")
    print(f"Lowest: {lowest:g}")

    print("=" * 40)


# FUNCTION 4: Main Menu
while True:

    print("\n===== STUDENT GRADE MANAGER =====")

    print("1. Add Student")
    print("2. Show Results")
    print("3. Quit")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":

        add_student()

    elif choice == "2":

        show_results()

    elif choice == "3":

        print("\nThank you for using Student Grade Manager!")

        break

    else:

        print("\nInvalid choice! Please enter 1, 2 or 3.")
