
# STUDENT MANAGEMENT SYSTEM

# PART 1: PYTHON DATA STRUCTURES


# A. LISTS

students_list = []

students_list.append("Ahmed")
students_list.append("Mohamed")
students_list.append("Ali")
students_list.append("Omar")
students_list.append("Sara")

print("\n===== LISTS =====")

print("All Students:", students_list)

students_list.append("Mona")

print("After Adding:", students_list)

if "Ali" in students_list:
    students_list.remove("Ali")

print("After Removing Ali:", students_list)

if "Ahmed" in students_list:
    print("Ahmed Found")
else:
    print("Ahmed Not Found")

print("Total Students:", len(students_list))


# B. DICTIONARIES

student_dict = {
    "id": 1,
    "name": "Ahmed",
    "age": 21,
    "email": "ahmed@example.com",
    "grade": 85
}

print("\n===== DICTIONARIES =====")

print("Student Information:", student_dict)

print("Student Name:", student_dict["name"])

print("Student Age:", student_dict["age"])

student_dict["grade"] = 95

print("Updated Grade:", student_dict["grade"])

new_student_dict = {
    "id": 2,
    "name": "Mona",
    "age": 24,
    "email": "mona@example.com",
    "grade": 90
}

students_dict_list = [student_dict, new_student_dict]

print("All Student Information:")

for student in students_dict_list:
    print(student)

# Remove student using ID

students_dict_list = [
    student for student in students_dict_list
    if student["id"] != 1
]

print("After Removing Student ID 1:")
print(students_dict_list)


# C. TUPLES

courses_tuple = (
    "Python",
    "JavaScript",
    "HTML",
    "CSS",
    "Database"
)

print("\n===== TUPLES =====")

print("Available Courses:", courses_tuple)

print("First Course:", courses_tuple[0])

if "Python" in courses_tuple:
    print("Python Course Exists")
else:
    print("Course Not Found")

print("Total Courses:", len(courses_tuple))


# PART 2: LISTS AND DICTIONARIES TOGETHER


nested_students = [
    {
        "id": 1,
        "name": "Ahmed",
        "age": 21,
        "email": "ahmed@example.com",
        "grade": 85
    },
    {
        "id": 2,
        "name": "Mohamed",
        "age": 22,
        "email": "mohamed@example.com",
        "grade": 90
    },
    {
        "id": 3,
        "name": "Ali",
        "age": 20,
        "email": "ali@example.com",
        "grade": 45
    },
    {
        "id": 4,
        "name": "Sara",
        "age": 21,
        "email": "sara@example.com",
        "grade": 75
    },
    {
        "id": 5,
        "name": "Mona",
        "age": 24,
        "email": "mona@example.com",
        "grade": 95
    }
]

print("\n===== NESTED DATA STRUCTURES =====")


# 1. Add New Student

nested_students.append({
    "id": 6,
    "name": "Omar",
    "age": 23,
    "email": "omar@example.com",
    "grade": 80
})


# 2. Display All Students

print("\nAll Students:")

for student in nested_students:
    print(student)


# 3. Search By ID

search_id = 2

for student in nested_students:
    if student["id"] == search_id:
        print("Student Found:", student)
        break
else:
    print("Student Not Found")


# 4. Search By Name

search_name = "Mona"

for student in nested_students:
    if student["name"].lower() == search_name.lower():
        print("Student Found:", student)
        break
else:
    print("Student Not Found")


# 5. Update Student Information

for student in nested_students:
    if student["id"] == 1:
        student["age"] = 22
        student["email"] = "ahmed_new@example.com"
        student["grade"] = 95
        print("Student Updated")
        break


# 6. Delete Student

delete_id = 3

for student in nested_students:
    if student["id"] == delete_id:
        nested_students.remove(student)
        print("Student Deleted")
        break


# 7. Calculate Average Grade

if len(nested_students) > 0:

    total = 0

    for student in nested_students:
        total += student["grade"]

    average = total / len(nested_students)

    print("Average Grade:", average)


# 8. Highest Grade

if len(nested_students) > 0:

    highest = max(
        nested_students,
        key=lambda s: s["grade"]
    )

    print("Highest Grade:", highest)


# 9. Lowest Grade

if len(nested_students) > 0:

    lowest = min(
        nested_students,
        key=lambda s: s["grade"]
    )

    print("Lowest Grade:", lowest)


# 10. Students Who Passed

print("\nStudents Who Passed:")

for student in nested_students:
    if student["grade"] >= 50:
        print(student)


# PART 3: FUNCTIONS


function_students = [
    {
        "id": 1,
        "name": "Ahmed",
        "age": 21,
        "email": "ahmed@example.com",
        "grade": 85
    },
    {
        "id": 2,
        "name": "Mona",
        "age": 24,
        "email": "mona@example.com",
        "grade": 90
    },
    {
        "id": 3,
        "name": "Ali",
        "age": 20,
        "email": "ali@example.com",
        "grade": 45
    }
]


# 1. Add Student

def add_student(students, student):

    students.append(student)

    print("Student Added Successfully")


# 2. Display Students

def display_students(students):

    for student in students:
        print(student)


# 3. Find Student

def find_student(students, student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None


# 4. Update Student

def update_student(students, student_id, new_grade):

    student = find_student(students, student_id)

    if student:
        student["grade"] = new_grade
        print("Student Updated Successfully")
    else:
        print("Student Not Found")


# 5. Delete Student

def delete_student(students, student_id):

    student = find_student(students, student_id)

    if student:
        students.remove(student)
        print("Student Deleted Successfully")
    else:
        print("Student Not Found")


# 6. Calculate Average

def calculate_average(students):

    if len(students) == 0:
        return 0

    total = 0

    for student in students:
        total += student["grade"]

    return total / len(students)


# 7. Get Top Student

def get_top_student(students):

    if len(students) == 0:
        return None

    return max(students, key=lambda s: s["grade"])


# Testing Functions

print("\n===== FUNCTIONS =====")

new_function_student = {
    "id": 4,
    "name": "Sara",
    "age": 22,
    "email": "sara@example.com",
    "grade": 95
}

add_student(function_students, new_function_student)

display_students(function_students)

print("Search Result:", find_student(function_students, 1))

update_student(function_students, 1, 98)

delete_student(function_students, 3)

print("Average:", calculate_average(function_students))

print("Top Student:", get_top_student(function_students))


# PART 4: STUDENT CLASS


class Student:

    def __init__(self, id, name, age, email, grade):

        self.id = id
        self.name = name
        self.age = age
        self.email = email
        self.grade = grade

    # Display Student Information

    def display_info(self):

        print("ID:", self.id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Email:", self.email)
        print("Grade:", self.grade)

    # Update Grade

    def update_grade(self, new_grade):

        self.grade = new_grade

        print("Grade Updated Successfully")

    # Check If Student Passed

    def is_passed(self):

        return self.grade >= 50

    # Get Student Name

    def get_student_name(self):

        return self.name


# Create Three Student Objects

student1 = Student(
    1, "Ahmed", 21, "ahmed@example.com", 85
)

student2 = Student(
    2, "Mohamed", 22, "mohamed@example.com", 90
)

student3 = Student(
    3, "Ali", 20, "ali@example.com", 45
)


# Test Student Methods

print("\n===== STUDENT CLASS =====")

student1.display_info()

student2.update_grade(95)

print("Student Name:", student2.get_student_name())

print("Student 1 Passed:", student1.is_passed())

print("Student 3 Passed:", student3.is_passed())



# PART 5: COURSE CLASS


class Course:

    def __init__(self, course_id, course_name, instructor, duration):

        self.course_id = course_id
        self.course_name = course_name
        self.instructor = instructor
        self.duration = duration

    # Display Course Information

    def display_course_info(self):

        print("Course ID:", self.course_id)
        print("Course Name:", self.course_name)
        print("Instructor:", self.instructor)
        print("Duration:", self.duration)

    # Update Instructor

    def update_instructor(self, new_instructor):

        self.instructor = new_instructor

        print("Instructor Updated Successfully")

    # Get Course Name

    def get_course_name(self):

        return self.course_name


# Create Three Course Objects

course1 = Course(1, "Python", "Ahmed", "3 Months")

course2 = Course(2, "JavaScript", "Mohamed", "2 Months")

course3 = Course(3, "Database", "Sara", "1 Month")


# Test Course Methods

print("\n===== COURSE CLASS =====")

course1.display_course_info()

course2.update_instructor("Mona")

print("Course Name:", course3.get_course_name())


# PART 6: STUDENT MANAGEMENT SYSTEM CLASS


class StudentManagementSystem:

    def __init__(self):

        self.students = []
        self.courses = []

    # 1. Add Student

    def add_student(self, student):

        for s in self.students:

            if s.id == student.id:

                print("Student ID Already Exists")

                return

        self.students.append(student)

        print("Student Added Successfully")

    # 2. Display Students

    def display_students(self):

        if len(self.students) == 0:

            print("No Students Found")

            return

        for student in self.students:

            student.display_info()

            print("------------------")

    # 3. Find Student

    def find_student(self, student_id):

        for student in self.students:

            if student.id == student_id:

                return student

        return None

    # 4. Delete Student

    def delete_student(self, student_id):

        student = self.find_student(student_id)

        if student:

            self.students.remove(student)

            print("Student Deleted Successfully")

        else:

            print("Student Not Found")

    # 5. Add Course

    def add_course(self, course):

        self.courses.append(course)

        print("Course Added Successfully")

    # 6. Display Courses

    def display_courses(self):

        if len(self.courses) == 0:

            print("No Courses Found")

            return

        for course in self.courses:

            course.display_course_info()

            print("------------------")

    # 7. Get Top Student

    def get_top_student(self):

        if len(self.students) == 0:

            return None

        return max(self.students, key=lambda s: s.grade)

    # 8. Calculate Average

    def calculate_average(self):

        if len(self.students) == 0:

            return 0

        total = 0

        for student in self.students:

            total += student.grade

        return total / len(self.students)


# PART 7: MAIN APPLICATION


# Create System Object

system = StudentManagementSystem()


# Add Initial Students

system.add_student(
    Student(1, "Ahmed", 21, "ahmed@example.com", 85)
)

system.add_student(
    Student(2, "Mohamed", 22, "mohamed@example.com", 90)
)

system.add_student(
    Student(3, "Ali", 20, "ali@example.com", 45)
)


# Add Initial Courses

system.add_course(
    Course(1, "Python", "Ahmed", "3 Months")
)

system.add_course(
    Course(2, "JavaScript", "Mona", "2 Months")
)

system.add_course(
    Course(3, "Database", "Sara", "1 Month")
)


# Main Menu

while True:

    print(" Student Management System ")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student Grade")
    print("5. Delete Student")
    print("6. Display All Courses")
    print("7. Add Course")
    print("8. Calculate Average Grades")
    print("9. Display Top Student")
    print("10. Exit")

    choice = input("Choose an option: ")


    # 1. Add Student

    if choice == "1":

        student_id = int(input("Enter Student ID: "))

        name = input("Enter Student Name: ")

        age = int(input("Enter Student Age: "))

        email = input("Enter Student Email: ")

        grade = float(input("Enter Student Grade: "))

        student = Student(
            student_id,
            name,
            age,
            email,
            grade
        )

        system.add_student(student)


    # 2. Display All Students

    elif choice == "2":

        system.display_students()


    # 3. Search Student

    elif choice == "3":

        student_id = int(input("Enter Student ID: "))

        student = system.find_student(student_id)

        if student:

            student.display_info()

        else:

            print("Student Not Found")


    # 4. Update Student Grade

    elif choice == "4":

        student_id = int(input("Enter Student ID: "))

        student = system.find_student(student_id)

        if student:

            new_grade = float(input("Enter New Grade: "))

            student.update_grade(new_grade)

        else:

            print("Student Not Found")


    # 5. Delete Student

    elif choice == "5":

        student_id = int(input("Enter Student ID: "))

        system.delete_student(student_id)


    # 6. Display All Courses

    elif choice == "6":

        system.display_courses()


    # 7. Add Course

    elif choice == "7":

        course_id = int(input("Enter Course ID: "))

        course_name = input("Enter Course Name: ")

        instructor = input("Enter Instructor Name: ")

        duration = input("Enter Course Duration: ")

        course = Course(
            course_id,
            course_name,
            instructor,
            duration
        )

        system.add_course(course)


    # 8. Calculate Average Grades

    elif choice == "8":

        average = system.calculate_average()

        print("Average Grades:", average)


    # 9. Display Top Student

    elif choice == "9":

        top_student = system.get_top_student()

        if top_student:

            print("Top Student:")

            top_student.display_info()

        else:

            print("No Students Found")


    # 10. Exit

    elif choice == "10":

        print("Thank You For Using Student Management System")

        break


    # Invalid Choice

    else:

        print("Invalid Choice! Please Try Again.")