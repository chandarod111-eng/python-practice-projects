#  || student Management System ||


students_list = []

def add_student(students_list):
    while True:
        name_input = input("Enter student name: ").strip()
        roll_no = input("Enter student roll no.: ").strip()

        if any(student["roll_no"] == roll_no for student in students_list):
            print("The roll number already exists. Try with a new one!")
            continue

        marks = input("Enter student marks: ").strip()
        try:
            marks_input = float(marks)
        except ValueError:
            print("Not valid! Please enter a number.")
            continue

        if marks_input < 0 or marks_input > 100:
            print("Marks must be between 0 and 100. Try again!")
            continue

        new_student = {
            "roll_no": roll_no,
            "name": name_input,
            "marks": marks_input
        }
        students_list.append(new_student)
        print(f"Successfully added {name_input}!\n")
        break

def show_student(students_list):
    if not students_list:
        print("\nStudent list is empty!\n")
    else:
        print("\n--- Registered Students ---")
        for i in students_list:
            print(f"Roll no. {i['roll_no']}: {i['name']} - {i['marks']}")
        print("-" * 27 + "\n")

def calculate_grades(students_list):
    if not students_list:
        print("\nStudent list is empty!\n")
        return
    print("\n--- Student Grades ---")
    for mark in students_list:
        score = mark["marks"]
        if score >= 80:
            grade = "A"
        elif score >= 60:
            grade = "B"
        elif score >= 40:
            grade = "C"
        else:
            grade = "Fail"
        print(f"Roll no. {mark['roll_no']}: {mark['name']} - Grade \"{grade}\"")
    print("-" * 22 + "\n")

def calculate_average(students_list):
    if not students_list:
        return 0.0
    total_marks = sum(student["marks"] for student in students_list)
    return total_marks / len(students_list)

def show_high_low(students_list):
    if not students_list:
        print("\nStudent list is empty!\n")
        return
    highest = students_list[0]
    lowest = students_list[0]
    for student in students_list:
        if student["marks"] > highest["marks"]:
            highest = student
        if student["marks"] < lowest["marks"]:
            lowest = student
    print("\n--- Class Performance Highlights ---")
    print(f"Highest Scorer: {highest['name']} (Roll: {highest['roll_no']}) with {highest['marks']} marks")
    print(f"Lowest Scorer: {lowest['name']} (Roll: {lowest['roll_no']}) with {lowest['marks']} marks")
    print("-" * 38 + "\n")

def search_student(students_list):
    if not students_list:
        print("\nStudent list is empty!\n")
        return

    roll_no_input = input("Enter roll no. to search student: ").strip()
    
    if not roll_no_input.isdigit() or int(roll_no_input) <= 0:
        print("Invalid Value! Please enter a positive number.\n")
        return

    for student in students_list:
        if roll_no_input == student["roll_no"]:
            print("\n--- Student Found ---")
            print(f"Roll no. {student['roll_no']}: {student['name']} - {student['marks']}")
            print("-" * 21 + "\n")
            return  
        
    print(f"\nRoll no. {roll_no_input} does not exist.\n")

while True:
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Calculate Grades")
    print("4. Show Class Average")
    print("5. Show Highest & Lowest Scorers")
    print("6. Search Student")
    print("7. Exit")
    
    choice = input("Choose an option (1-7): ").strip()
    
    if choice == '1':
        add_student(students_list)
    elif choice == '2':
        show_student(students_list)
    elif choice == '3':
        calculate_grades(students_list)
    elif choice == '4':
        avg = calculate_average(students_list)
        print(f"\nClass Average Marks: {avg:.2f}\n")
    elif choice == '5':
        show_high_low(students_list)
    elif choice == '6':
        search_student(students_list)
    elif choice == '7':
        print("\nExiting program. Final Student List:")
        show_student(students_list)
        print("Goodbye!")
        break
    else:
        print("\nInvalid choice! Please select between 1 and 7.\n")
