
# Part 1 - Variables, Input & Output

# 1
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"My name is {name} and I am {age} years old.")


# 2
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Sum = {num1 + num2}")
print(f"Subtraction = {num1 - num2}")
print(f"Multiplication = {num1 * num2}")

if num2 != 0:
    print(f"Division = {num1 / num2}")
else:
    print("Cannot divide by zero")


# 3
product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

total_price = price * quantity

print(f"Product: {product_name}")
print(f"Total Price = {total_price}")


# 4
value = input("Enter a valid number: ")

string_value = str(value)
int_value = int(value)
float_value = float(value)
bool_value = bool(value)

print(f"String: {string_value}")
print(f"Integer: {int_value}")
print(f"Float: {float_value}")
print(f"Boolean: {bool_value}")


# Part 2 - if / elif / else

# 5
mark = float(input("Enter your mark: "))

if mark >= 90:
    print("Excellent")
elif mark >= 80:
    print("Very Good")
elif mark >= 70:
    print("Good")
elif mark >= 50:
    print("Pass")
else:
    print("Fail")


# 6
number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# 7
age = int(input("Enter your age: "))

if age >= 18:
    print("You can register")
else:
    remaining = 18 - age
    print(f"You need {remaining} more years to register")


# 8
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

if num1 >= num2 and num1 >= num3:
    print(f"Largest number is {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"Largest number is {num2}")
else:
    print(f"Largest number is {num3}")


# Part 3 - match / case

# 9
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operation = input("Enter operation (+, -, *, /): ")

match operation:
    case "+":
        print(f"Result = {num1 + num2}")
    case "-":
        print(f"Result = {num1 - num2}")
    case "*":
        print(f"Result = {num1 * num2}")
    case "/":
        if num2 != 0:
            print(f"Result = {num1 / num2}")
        else:
            print("Cannot divide by zero")
    case _:
        print("Invalid operation")


# 10
day = int(input("Enter a number from 1 to 7: "))

match day:
    case 1:
        print("Saturday")
    case 2:
        print("Sunday")
    case 3:
        print("Monday")
    case 4:
        print("Tuesday")
    case 5:
        print("Wednesday")
    case 6:
        print("Thursday")
    case 7:
        print("Friday")
    case _:
        print("Invalid choice")


# 11
print("1. View Profile")
print("2. Edit Profile")
print("3. Logout")

choice = int(input("Enter your choice: "))

match choice:
    case 1:
        print("Viewing Profile")
    case 2:
        print("Editing Profile")
    case 3:
        print("Logging out")
    case _:
        print("Invalid choice")


# Part 4 - for / in / range

#  12
for i in range(1, 51):
    print(i)


#  13
for i in range(2, 101, 2):
    print(i)


#  14
number = int(input("Enter a number: "))

for i in range(1, 13):
    print(f"{number} x {i} = {number * i}")


#  15
n = int(input("Enter N: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print(f"Total Sum = {total}")


#  16
names = []

for i in range(5):
    name = input("Enter student name: ")
    names.append(name)

print("Students Names:")

for name in names:
    print(name)



# Part 5 - while Loop


# 17
i = 10

while i >= 1:
    print(i)
    i = i - 1


# 18
password = "12345"

user_password = input("Enter password: ")

while user_password != password:
    print("Incorrect password")
    user_password = input("Try again: ")

print("Login successful")


# 19
total = 0

number = float(input("Enter a number (0 to stop): "))

while number != 0:
    total = total + number
    number = float(input("Enter a number (0 to stop): "))

print(f"Total Sum = {total}")


# 20
choice = 0

while choice != 4:

    print("\n----- MENU -----")
    print("1. Add")
    print("2. View")
    print("3. Update")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Add selected")
    elif choice == 2:
        print("View selected")
    elif choice == 3:
        print("Update selected")
    elif choice == 4:
        print("Goodbye!")
    else:
        print("Invalid choice")



# Part 6 - Lists & List Methods

# 21
products = ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"]

print(products)


#  22
products.append("Headphones")

print(products)


#  23
products.insert(2, "Tablet")

print(products)


#  24
new_products = ["Mobile", "Smart Watch", "Camera"]

products.extend(new_products)

print(products)


#  25
print(f"Number of products = {len(products)}")


#  26
products.append("Laptop")

count_product = products.count("Laptop")

print(f"Laptop appears {count_product} times")


#  27
products.remove("Mouse")

print(products)


#  28
removed_product = products.pop()

print(f"Removed product: {removed_product}")
print(products)


#  29
del products[1]

print(products)


#  30
old_products = ["Laptop", "Mouse", "Keyboard"]

old_products.clear()

print(old_products)


# Part 7 - List Indexing & Slicing

#  31
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(f"First item = {numbers[0]}")
print(f"Last item = {numbers[-1]}")


#  32
print(numbers[0:5])


#  33
print(numbers[2:7])


#  34
print(numbers[0:10:2])


#  35
print(numbers[::-1])


#  36
middle_numbers = numbers[3:7]

print(middle_numbers)


# Part 8 - Mini Project
# Student Grades Manager

#  37
student_names = []
student_grades = []


#  38
choice = 0

while choice != 6:

    print("\n===== STUDENT GRADES MANAGER =====")

    print("1. Add Student")
    print("2. Show Students")
    print("3. Count a Grade")
    print("4. Remove Student")
    print("5. Show Summary")
    print("6. Exit")

    choice = int(input("Enter your choice: "))


    #  39 - Add Student
    if choice == 1:

        name = input("Enter student name: ")
        grade = float(input("Enter student grade: "))

        student_names.append(name)
        student_grades.append(grade)

        print("Student added successfully!")


    #  40 - Show Students
    elif choice == 2:

        if len(student_names) == 0:
            print("No students found")

        else:
            print("\nStudent List:")

            for i in range(len(student_names)):

                print(f"Name: {student_names[i]} | Grade: {student_grades[i]}")


    #  41 - Count a Grade
    elif choice == 3:

        grade = float(input("Enter grade to count: "))

        grade_count = student_grades.count(grade)

        print(f"This grade appears {grade_count} times")


    #  42 - Remove Student
    elif choice == 4:

        name = input("Enter student name to remove: ")

        index = 0
        found = False

        while index < len(student_names) and found == False:

            if student_names[index] == name:
                found = True

            else:
                index = index + 1

        if found == True:

            student_names.pop(index)
            student_grades.pop(index)

            print("Student removed successfully!")

        else:
            print("Student not found")


    #  43 - Show Summary
    elif choice == 5:

        print(f"Total Students = {len(student_names)}")

        print("\nStudents Summary:")

        for i in range(len(student_names)):

            print(f"Name: {student_names[i]} | Grade: {student_grades[i]}")


    #  44 - Exit
    elif choice == 6:

        print("Goodbye!")


    else:

        print("Invalid choice")

