from file_handler import load_students, save_students
students = load_students()
def generate_student_id():

    if len(students) == 0:
        return "101"

    last_id = int(students[-1]["id"])

    return str(last_id + 1)


# Add Student
def add_student():

    student_id = generate_student_id()

    print(f"\nGenerated Student ID : {student_id}")

    while True:
        name = input("Enter Student Name: ").strip()

        if name == "":
            print("❌ Name cannot be empty.")
        elif not name.replace(" ","").isalpha():
            print("❌Name cannot be numbers")
        else:
            break

    while True:
        age = input("Enter Student Age: ").strip()

        if age.isdigit():
            age = int(age)
            if age>0:
                break
            else:
                print("❌ Age must be greater than 0.")
        else:
            print("❌ Age must be a number.")

    while True:
        course = input("Enter Course: ").strip()

        if course == "":
            print("❌ Course cannot be empty.")
        else:
            break

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
   
    save_students(students)

    print("\n✅ Student Added Successfully!")
    input("\n Press Enter To continue")


# View Students
def view_students():

    if not students:
        print("\nNo Students Found!")
        return

    print("\n======================= STUDENT LIST ========================")
    print("+----------+--------------------+--------+--------------------+")
    print(f"| {'ID':<8} | {'Name':<18} | {'Age':<6} | {'Course':<18} |")
    print("+----------+--------------------+--------+--------------------+")


    for student in students:
       print(f"| {student['id']:<8} | {student['name']:<18} | {student['age']:<6} | {student['course']:<18} |")
    print("+----------+--------------------+--------+--------------------+")
    input("\n Press Enter to Continue")


# Search Student
def search_student():

    search = int(input(
        "How do you want to search?\n"
        "1. By ID\n"
        "2. By Name\n"
        "3. By Age\n"
        "4. By Course\n"
    ))

    if search not in range(1, 5):
        print("Choose a valid option")
        return

    found = False

    if search == 1:
        student_id = input("Enter Student ID to Search: ")

        for student in students:
            if student["id"] == student_id:
                found = True

                print(f"| {'ID':<8} | {'Name':<18} | {'Age':<6} | {'Course':<18} |")
                print("+----------+--------------------+--------+--------------------+")
                print(f"| {student['id']:<8} | {student['name']:<18} | {student['age']:<6} | {student['course']:<18} |")
                print("+----------+--------------------+--------+--------------------+")

    elif search == 2:
        name = input("Enter Student Name to Search: ")

        print(f"| {'ID':<8} | {'Name':<18} | {'Age':<6} | {'Course':<18} |")
        print("+----------+--------------------+--------+--------------------+")

        for student in students:
            if student["name"].lower() == name.lower():
                found = True

                print(f"| {student['id']:<8} | {student['name']:<18} | {student['age']:<6} | {student['course']:<18} |")

        print("+----------+--------------------+--------+--------------------+")

    elif search == 3:
        age = int(input("Enter Student Age to Search: "))

        print(f"| {'ID':<8} | {'Name':<18} | {'Age':<6} | {'Course':<18} |")
        print("+----------+--------------------+--------+--------------------+")

        for student in students:
            if student["age"] == age:
                found = True

                print(f"| {student['id']:<8} | {student['name']:<18} | {student['age']:<6} | {student['course']:<18} |")

        print("+----------+--------------------+--------+--------------------+")

    elif search == 4:
        course = input("Enter Student Course to Search: ")

        print(f"| {'ID':<8} | {'Name':<18} | {'Age':<6} | {'Course':<18} |")
        print("+----------+--------------------+--------+--------------------+")

        for student in students:
            if student["course"].lower() == course.lower():
                found = True

                print(f"| {student['id']:<8} | {student['name']:<18} | {student['age']:<6} | {student['course']:<18} |")

        print("+----------+--------------------+--------+--------------------+")

    if not found:
        print("\nStudent Not Found!")

    input("\nPress Enter to Continue")

# Update Student
# Update Student
def update_student():

    student_id = input("Enter Student ID to Update: ")

    for student in students:

        if student["id"] == student_id:

            # Update Name
            while True:
                name = input("Enter New Name: ").strip()

                if name == "":
                    print("❌ Name cannot be empty.")
                elif not name.replace(" ", "").isalpha():
                    print("❌ Name cannot contain numbers.")
                else:
                    break

            # Update Age
            while True:
                age = input("Enter New Age: ").strip()

                if age.isdigit():
                    age = int(age)

                    if age > 0:
                        break
                    else:
                        print("❌ Age must be greater than 0.")
                else:
                    print("❌ Age must be a number.")

            # Update Course
            while True:
                course = input("Enter New Course: ").strip()

                if course == "":
                    print("❌ Course cannot be empty.")
                else:
                    break

            student["name"] = name
            student["age"] = age
            student["course"] = course

            save_students(students)

            print("\n✅ Student Updated Successfully!")
            input("\nPress Enter to Continue")

            return

    print("\n❌ Student Not Found!")
    input("\nPress Enter to Continue")


# Delete Student
# Delete Student
def delete_student():

    student_id = input("Enter Student ID to Delete: ")

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found:")
            print(f"ID     : {student['id']}")
            print(f"Name   : {student['name']}")
            print(f"Age    : {student['age']}")
            print(f"Course : {student['course']}")

            while True:
                confirm = input("\nAre you sure you want to delete this student? (y/n): ").strip().lower()

                if confirm == "y":
                    students.remove(student)
                    save_students(students)

                    print("\n✅ Student Deleted Successfully!")
                    break

                elif confirm == "n":
                    print("\n❌ Delete cancelled.")
                    break

                else:
                    print("❌ Please enter 'y' for yes or 'n' for no.")

            input("\nPress Enter to Continue")
            return

    print("\n❌ Student Not Found!")
    input("\nPress Enter to Continue")


# Total Students
def total_students():
    print(f"\nTotal Students : {len(students)}")
    input("\nPress Enter to Continue")