from datetime import date

students = []
attendance = {}

while True:
    print("\n======MENU======")
    print("1. Add Student")
    print("2. Mark Attendance")
    print("3. View Attendance")
    print("4. Exit")

    choice = input("\n Enter choice: ")

    # Add Student
    if choice == "1":
        roll = input("Roll Number: ")
        name = input("Name: ")

        students.append(roll)
        attendance[roll] = {}
        print("Student added")

    # Mark Attendance
    elif choice == "2":
        today = str(date.today())

        for roll in students:
            status = input(f"Roll no - {roll} (P/A): ")

            if status.upper() == "P":
                attendance[roll][today] = "Present"
            else:
                attendance[roll][today] = "Absent"

        print("Attendance saved")

    # View Attendance
    elif choice == "3":
        roll = input("Enter Roll Number: ")

        if roll in attendance:
            for d in attendance[roll]:
                print(d, "->", attendance[roll][d])
        else:
            print("Student not found")

    # Exit
    elif choice == "4":
        print("Bye ")
        break

    else:
        print("Invalid choice")
