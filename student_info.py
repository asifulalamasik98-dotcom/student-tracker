student = {}
while True:
    print("------ Student Information -----")
    print("1. Add student")
    print("2. View students")
    print("3. Check student")
    print("4. Exit")
    choice = int(input("Enter your choice:"))

    if choice == 1:
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name] = marks
        print(name, "successfully added")
    elif choice == 2:
        if not student:
            print("Student not found")
        else:
            for name,marks in student.items():
                print(name, ":", marks)
    elif choice == 3:
        name = input("Enter student name: ")
        if name in student:
            marks = student[name]
            if marks>=90:
                print("A")
            elif marks>=86:
                print("A-")
            elif marks>=80:
                print("B+")
            elif marks >=75:
                print("B")
            elif marks>=70:
                print("B-")
            else:
                print("F")
    elif choice == 4:
        print("   Exit   ")
        break


            
                 
                 
                 
