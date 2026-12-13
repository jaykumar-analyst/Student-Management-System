
#=================age validation function=======================
def validate_age(age_str):
    try:
        age=int(age_str)
        if 16<=age<=60:
            return age
        print("ValidationError: age must be between 16 to 60. ")
    except ValueError:
        print("Invalid Input: Please enter numerical digits for age. ")
    return None

#======================course validation function===============================
def validate_course(course_str,allowed_course):
    cleaned=course_str.strip().lower()

    if not cleaned:
        print("ValidationError: Corse cannot be empty.")
        return None
    
    for original_corse in allowed_course:
        if original_corse.lower()==cleaned:
            return original_corse
    print(f"ValidationError: '{course_str}' is not a valid course choice. ")
    return None

#======================marks valoidation function=============================
def validate_marks(marks_str):
    try:
        score=int(marks_str)
        if 0<=score<=100:
            return score
        print("ValidationError: Marks must be between 0 to 100. ")
    except ValueError:
        print("Invalid Input: Plaese enter integers only. ")
    return None

#=================gender validation fuction================================
def validate_gender(gender_str):

    cleaned = gender_str.strip().lower()

    if not cleaned:
        print("ValidationError: Gender cannot be empty.")
        return None

    if cleaned == "male":
        return "Male"

    if cleaned == "female":
        return "Female"

    print("ValidationError: Gender must be Male or Female.")
    return None
#======================city validation function=============================
def validate_city(city_str):
    cleaned = city_str.strip()
    if not cleaned:
        print("ValidationError: City cannot be empty.")
        return None
    if any(char.isdigit() for char in cleaned):
        print("ValidationError: City cannot contain numbers.")
        return None
    return " ".join(word.capitalize() for word in cleaned.split())
