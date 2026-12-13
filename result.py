import student
def generate_result(student_db):

    print("\n------ Generate Result ------")

    if not student_db:
        print("No student records found.")
        return

    try:
        student_id = int(input("Enter Student ID: "))

        if student_id <= 0:
            print("Error: Student ID must be greater than 0.")
            return

    except ValueError:
        print("Invalid ID! Please enter number only.")
        return

    for student in student_db:

        if student["student ID"] == student_id:

            if not student["marks"]:
                print("Marks have not been entered yet.")
                return

            total = sum(student["marks"].values())

            percentage = total / len(student["marks"])

            if all(mark >= 40 for mark in student["marks"].values()):
                status = "PASS"
            else:
                status = "FAIL"

            student["result"] = {
                "total": total,
                "percentage": percentage,
                "status": status
            }

            print(f"\nStudent Name: {student['name']}")
            print(f"Total: {total}")
            print(f"Percentage: {percentage:.2f}%")
            print(f"Status: {status}")

            return

    print("Student ID not found.")

def generate_class_report(student_db):

    print("\n" + "=" * 60)
    print(f"{'CLASS REPORT':^60}")
    print("=" * 60)

    if not student_db:
        print("No student records found.")
        return

    total_students = len(student_db)
    passed_students = 0
    failed_students = 0
    percentages = []

    for student in student_db:

        if not student["result"]:
            continue

        percentage = student["result"]["percentage"]
        percentages.append(percentage)

        if student["result"]["status"] == "PASS":
            passed_students += 1
        else:
            failed_students += 1

    if not percentages:
        print("No results available.")
        return

    average_percentage = sum(percentages) / len(percentages)
    highest_percentage = max(percentages)
    lowest_percentage = min(percentages)

    print(f"Total Students     : {total_students}")
    print(f"Students with Result: {len(percentages)}")
    print(f"Passed Students    : {passed_students}")
    print(f"Failed Students    : {failed_students}")
    print(f"Average Percentage : {average_percentage:.2f}%")
    print(f"Highest Percentage : {highest_percentage:.2f}%")
    print(f"Lowest Percentage  : {lowest_percentage:.2f}%")

    print("=" * 60)