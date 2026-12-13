import student

REQUIRED_SUBJECTS = ("Python", "SQL", "Excel", "Power BI", "Statistics")


def calculate_result(marks):
    """Calculate a result only when all five subject marks are available."""
    missing = [subject for subject in REQUIRED_SUBJECTS if subject not in marks]
    if missing:
        raise ValueError("Marks are incomplete. Missing: " + ", ".join(missing))
    scores = [marks[subject] for subject in REQUIRED_SUBJECTS]
    if any(not isinstance(score, int) or not 0 <= score <= 100 for score in scores):
        raise ValueError("Every subject mark must be an integer from 0 to 100.")
    total = sum(scores)
    percentage = total / len(REQUIRED_SUBJECTS)
    status = "PASS" if all(score >= 40 for score in scores) else "FAIL"
    return {"total": total, "percentage": percentage, "status": status}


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
    for record in student_db:
        if record["student ID"] == student_id:
            try:
                record["result"] = calculate_result(record["marks"])
            except ValueError as error:
                print(str(error))
                return
            print(f"\nStudent Name: {record['name']}")
            print(f"Total: {record['result']['total']}")
            print(f"Percentage: {record['result']['percentage']:.2f}%")
            print(f"Status: {record['result']['status']}")
            return
    print("Student ID not found.")


def generate_class_report(student_db):
    print("\n" + "=" * 60)
    print(f"{'CLASS REPORT':^60}")
    print("=" * 60)
    if not student_db:
        print("No student records found.")
        return
    results = [record["result"] for record in student_db if record.get("result")]
    if not results:
        print("No results available.")
        return
    percentages = [item["percentage"] for item in results]
    passed = sum(item["status"] == "PASS" for item in results)
    failed = len(results) - passed
    print(f"Total Students      : {len(student_db)}")
    print(f"Students with Result: {len(results)}")
    print(f"Passed Students     : {passed}")
    print(f"Failed Students     : {failed}")
    print(f"Average Percentage : {sum(percentages) / len(percentages):.2f}%")
    print(f"Highest Percentage : {max(percentages):.2f}%")
    print(f"Lowest Percentage  : {min(percentages):.2f}%")
    print("=" * 60)
