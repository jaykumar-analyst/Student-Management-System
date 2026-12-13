def generate_summary(student_db):

    print("\n" + "=" * 60)
    print(f"{'STUDENT SUMMARY':^60}")
    print("=" * 60)

    if not student_db:
        print("No student records found.")
        return

    cities = set()
    courses = set()
    genders = set()

    for student in student_db:
        cities.add(student["city"])
        courses.add(student["course"])
        genders.add(student["gender"])

    print(f"\nTotal Students : {len(student_db)}")

    print(f"\nUnique Cities   : {len(cities)}")
    print("Cities:")
    for city in sorted(cities):
        print(f"  - {city}")

    print(f"\nUnique Courses  : {len(courses)}")
    print("Courses:")
    for course in sorted(courses):
        print(f"  - {course}")

    print(f"\nUnique Genders  : {len(genders)}")
    print("Genders:")
    for gender in sorted(genders):
        print(f"  - {gender}")

    print("=" * 60)