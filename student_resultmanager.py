student = {}

while True:
    print("Student Result Manager")
    print("1. Add student\n2. View Student\n3. Check result\n4. Exit")
    
    choice = input("Enter your choice : ")
    if choice == "1":
        name = input("Enter student name : ")
        marks = float(input("Enter marks : "))
        student[name]=marks
        print("New student added")
        
    elif choice == "2":
        name = input("Enter student name : ")
        if name in student :
            print(f"{name}: {student[name]}")
        else:
            print("No student found")
            
    elif choice == "3":
        name = input("Enter student name : ")
        if name in student:
            marks = student[name]
            if marks>=35:
                print("Pass")
                
            else:
                print("Fail")
                
        else:
            print("No student found")
            
    elif choice == "4":
        print("Exiting the program")
        break
    
    else:
        print("Invalid choice")       