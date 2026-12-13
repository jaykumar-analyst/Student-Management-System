import validators
student_db=[]
allowed_courses=("Python", "Database", "Computer", "English", "Mathematics")
subjects = ("Python", "SQL", "Excel", "Power BI", "Statistics")

#=========================================================ADD STUDENTS==============================================================
def run_add_student():
    print("\n--------Add Student----------")
    try:
        num_students=int(input("How many students do you want to add?: "))
        if num_students<=0:#check student number of student not 0.
            print("Please enter a number greter than 0. ")
            return#stop the current function and go back to the main menu.
        if num_students>50:#maximum student
            print("ValidationError: You can only add up to 50 student at a time. ")
            return#stop the current function and go back to the main menu.
    except ValueError:
        print("Invalid Number! Returning to menu. ")
        return#stop the current function and go back to the main menu.

    for i in range(num_students):
        print(f"\nEntering details for student {i+1}:")

        # 1. Unique ID Check
        while True:
            try:
                student_id =int(input("Enter Student ID: "))
                if student_id<=0:
                    print("Error: Student ID cannot be empty.")
                    continue#skip 
                if any(student["student ID"]==student_id for student in student_db):#check student id exist or not
                    print(f"ValidationError: ID '{student_id}' already exists.")
                    continue
                break
            except ValueError:
                print("Invalid ID! you can write only numarical value. ")
            
        # 2. Non-Empty Name Check
        while True:
            try:
                name = input("Enter Name: ").strip().title()
                if not name:
                    print("ValidationError: Name field cannot be left empty.")
                    continue
                if any(char.isdigit() for char in name):#check is digit or not
                    print("Error: Name cannot contain numbers. ")
                    continue
                break
            except ValueError:
                print("Invalid Name!" )

        # 3. Validated Age Check
        while True:
            age_input = input("Enter Age: ")
            age = validators.validate_age(age_input)
            if age is not None:
                break

        while True:

            gender_input = input("Enter Gender (Male/Female): ")

            gender = validators.validate_gender(gender_input)

            if gender is not None:
                break

        while True:
            city = validators.validate_city(input("Enter City: "))
            if city is not None:
                break

        # 4. Validated Course Check
        while True:
            print(f"Allowed Courses: {allowed_courses}")
            course_input = input("Enter course: ")
            course = validators.validate_course(course_input, allowed_courses)
            if course is not None:
                break

        # Store layout structured precisely for future marks processing
        student= {
            "student ID":student_id,
            "name": name,
            "age": age,
            "gender": gender,
            "city": city,
            "course": course,
            "marks": {},
            "result": {}
        }
        student_db.append(student)
        print(f"Student '{name}' successfully registered.")

#=======================================================VIEW STUDENTS====================================================================================
def run_view_students():
   
    print("\n" + "=" * 80)
    print(f"{'VIEW ALL STUDENTS':^80}")
    print("=" * 80)
    if not student_db:
        print("\n [!] No student records found. Please add a student first.\n")
        print("=" * 80)
        return
        
    print(f"{'ID':<10} {'Name':<18} {'Age':<6} {'Gender':<10} {'City':<14} {'Course':<15}")
    print("-" * 80)
    for student in student_db:
        # Handle string layout truncation to prevent visual table overflow breaking
        short_name = student['name'][:15] + ".." if len(student['name']) > 17 else student['name']
        short_city = student['city'][:11] + ".." if len(student['city']) > 13 else student['city']
        
        print(f"{student['student ID']:<10} {short_name:<18} {student['age']:<6} {student['gender']:<10} {short_city:<14} {student['course']:<15}")
    print("=" * 80)

#==========================================================SEARCH STUDENTS=====================================================================================
def run_search_student():

    print("\n" + "=" * 60)
    print(f"{'SEARCH STUDENT':^60}")
    print("=" * 60)

    if not student_db:
        print("\n[!] No student records found.")
        return

    print("\nSearch By:")
    print("1. Student ID")
    print("2. Name")
    print("3. City")
    print("4. Course")

    try:
        choice = int(input("Enter your choice: "))

        if choice < 1 or choice > 4:
            print("Invalid choice! Please choose 1 to 4.")
            return

    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    # Search by ID
    if choice == 1:

        try:
            search_id = int(input("Enter Student ID: "))

            if search_id <= 0:
                print("Error: Student ID must be greater than 0.")
                return

        except ValueError:
            print("Invalid ID! Please enter numbers only.")
            return

        found = False

        for student in student_db:
            if student["student ID"] == search_id:
                print_student(student)
                found = True

        if not found:
            print("Student not found.")


    # Search by Name
    elif choice == 2:

        search_name = input("Enter Name: ").strip().lower()

        if not search_name:
            print("Error: Name cannot be empty.")
            return

        found = False

        for student in student_db:
            if search_name in student["name"].lower():
                print_student(student)
                found = True

        if not found:
            print("Student not found.")


    # Search by City
    elif choice == 3:

        search_city = input("Enter City: ").strip().lower()

        if not search_city:
            print("Error: City cannot be empty.")
            return

        found = False

        for student in student_db:
            if search_city in student["city"].lower():
                print_student(student)
                found = True

        if not found:
            print("Student not found.")


    # Search by Course
    elif choice == 4:

        search_course = input("Enter Course: ").strip().lower()

        if not search_course:
            print("Error: Course cannot be empty.")
            return

        found = False

        for student in student_db:
            if search_course == student["course"].lower():
                print_student(student)
                found = True

        if not found:
            print("Student not found.")
def print_student(student):

    print("\n" + "-" * 40)
    print(f"Student ID : {student['student ID']}")
    print(f"Name       : {student['name']}")
    print(f"Age        : {student['age']}")
    print(f"Gender     : {student['gender']}")
    print(f"City       : {student['city']}")
    print(f"Course     : {student['course']}")
    print("-" * 40)


#==========================================================update student===========================================================================
def run_update_student():

    print("\n------ Update Student ------")

    if not student_db:
        print("No student records found.")
        return

    try:
        sid = int(input("Enter Student ID to update: "))

        if sid <= 0:
            print("Error: Student ID must be greater than 0.")
            return

    except ValueError:
        print("Invalid ID! Please enter number only.")
        return

    for student in student_db:

        if student["student ID"] == sid:

            print("\nSelect the field to update:")
            print("1. Name")
            print("2. Age")
            print("3. Gender")
            print("4. City")
            print("5. Course")

            choice = input("Enter field option (1-5): ").strip()

            if choice == "1":

                while True:
                    name = input("Enter New Name: ").strip().title()

                    if not name:
                        print("Error: Name cannot be empty.")
                        continue

                    if any(char.isdigit() for char in name):
                        print("Error: Name cannot contain numbers.")
                        continue

                    student["name"] = name
                    break

            elif choice == "2":

                while True:
                    age = validators.validate_age(
                        input("Enter New Age: ")
                    )

                    if age is not None:
                        student["age"] = age
                        break

            elif choice == "3":

                while True:
                    gender = validators.validate_gender(
                        input("Enter New Gender (Male/Female): ")
                    )

                    if gender is not None:
                        student["gender"] = gender
                        break

            elif choice == "4":

                while True:
                    city = validators.validate_city(input("Enter New City: "))

                    if not city:
                        print("Error: City cannot be empty.")
                        continue

                    if any(char.isdigit() for char in city):
                        print("Error: City cannot contain numbers.")
                        continue

                    student["city"] = city
                    break

            elif choice == "5":

                while True:
                    course = validators.validate_course(
                        input("Enter New Course: "),
                        allowed_courses
                    )

                    if course is not None:
                        student["course"] = course
                        break

            else:
                print("Invalid selection.")
                return

            print("Record updated successfully.")
            return

    print("Error: Student ID not found.")
def run_delete_student():

    print("\n------ Delete Student ------")

    if not student_db:
        print("No student records found.")
        return

    try:
        sid = int(input("Enter Student ID to delete: "))

        if sid <= 0:
            print("Error: Student ID must be greater than 0.")
            return

    except ValueError:
        print("Invalid ID! Please enter number only.")
        return

    for student in student_db:

        if student["student ID"] == sid:

            confirm = input(
                f"Are you sure you want to delete "
                f"{student['name']}? (yes/no): "
            ).strip().lower()

            if confirm in ["yes", "y"]:
                student_db.remove(student)
                print("Record deleted successfully.")
            else:
                print("Deletion canceled.")

            return

    print("Error: Student ID not found.")
def add_marks():

    print("\n" + "=" * 60)
    print(f"{'ADD MARKS':^60}")
    print("=" * 60)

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

            print(f"\nStudent Found: {student['name']}")
            print("-" * 80)

            for subject in subjects:

                while True:

                    marks_input = input(
                        f"Enter marks for {subject}: "
                    )

                    marks = validators.validate_marks(marks_input)

                    if marks is not None:
                        student["marks"][subject] = marks
                        student["result"] = {}
                        break

            print("\n[✓] Marks added successfully.")
            return

    print(f"\n[!] Student ID '{student_id}' not found.")