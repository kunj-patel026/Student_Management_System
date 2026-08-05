from student import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student,
    total_students
)

while True:
    print("\n" + "=" * 50)
    print("      STUDENT MANAGEMENT SYSTEM")
    print("=" * 50)

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Total Students")
    print("7. Exit")
    

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        total_students()
    

    elif choice == "7":
         print("\nThank You for using Student Management System.")
         break
        
    else:
         print("\n❌ Invalid Choice! Please try again.")
   
    