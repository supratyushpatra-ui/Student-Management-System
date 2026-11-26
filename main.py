from database import create_table

from students import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)


def main():

    create_table()

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("0. Exit")

        choice = input("Enter your choice: ")

        try:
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

            elif choice == "0":
                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice. Try again.")

        except ValueError:
            print("Please enter valid numeric information.")


if __name__ == "__main__":
    main()