# complete mini project for the student management system for a college

import os, json

# os.remove("Data/students.json")

# save student data in a file
def save_student(data):
    os.makedirs("Data", exist_ok=True) # if there is no directory then make the directory
    with open("Data/students.json",'w',encoding="utf-8") as f:
            json.dump(data,f,indent=4)



# load student from stored file
def load_student():
    try:
        with open("Data/students.json",'r',encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:    # used to handle if file exist but data is corrupted or empty
        print("student data fail is empty or corrupted.")
        return []
    return data


#checking input prompt
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("please enter valid number")

# Add new student record
def add_student():
    print("╔" + "=" * 83 + "╗")
    print("║" + f"{'ADD NEW STUDENT':^83}" + "║")
    print("╚" + "=" * 83 + "╝")
    student = load_student()
    check = True
    while check:
        
        student_id = get_int("\nStudent ID: ")
        # for s in student:
        #             if s["student_id"] == student_id:
        #                 existing_id = True
        #                 break
        # another approach
        existing_id =any( s["student_id"] == student_id for s in student)  # returns True if exist or false if not
                
        if existing_id:
            print("Student ID already exists. Try another")
            continue
        
        full_name = input("Full Name: ")
        if not full_name:
            print("Name cannot be empty")
            continue
        
        age = get_int("Age: ")
        
        if age <= 0:
            print("Age must be positive")
            continue

        department = input("Department: ")
        semester = int(input("Semester: "))
        if semester < 1 or semester > 8:
            print("semester must be between 1 to 8")
            continue

        print("Enter subject marks:")
        python = get_int("Python: ")
        mathematics = get_int("Mathematics: ")
        statistics = get_int("Statistics: ")
        database = get_int("Database: ")

        marks = (python, mathematics, statistics,database)
        for val in marks:
            if val < 0 or val > 100:
                print("marks must be between 0 to 100")
                break

        data ={
            "student_id":student_id,
            "name":full_name,
            "age":age,
            "department":department,
            "semester":semester,
            "mark": {
                "python":python,
                "mathematics":mathematics,
                "statistics":statistics,
                "database":database
            }
        }
       
        student.append(data)
        save_student(student)

# ask user if continue adding student
        cycle = input("Add Next Student? y/n: ").lower()
        if cycle in ("no","n"):
            check = False  
    


# view students details
def view_student():
    student = load_student()
    total_count = len(student)
   
    print("╔" + "="*83 + "╗")
    print("║" + f"{'STUDENT RECORDS':^83}" + "║")
    print("╚" + "="*83 + "╝")
    if not student:
        print("\nEmpty record \n")
        return
    print(f"{'ID':<5}{'Name':<20}{'Age':<5}{'Department':<25}{'Semester':<15}{'Average':<15}")
    for s in student:
        marks = s["mark"]
        average = sum(marks.values())/len(marks)
        print(f"{s['student_id']:<5}"f"{s['name']:<20}"f"{s['age']:<5}"f"{s['department']:<25}"f"{s['semester']:<15}"f"{average:<15}")

    print("=" *85)
    print(f"Total Student:  {total_count}".ljust(85)) #keep at the left
    print("=" *85)

# searching student by id and displaying the data of the student
def search_Student():
    student = load_student()
    print( "╔"+"="*103 +"╗")
    print("║" + f"{'STUDENT RECORDS':^103}" + "║")
    print("╚" + "="*103 + "╝")

    student_id = get_int("\nEnter Student id: ")
    print(f"{'ID':<5}{'Name':<20}{'Age':<5}{'Department':<25}{'Semester':<15}{'Physics':<15}{'Mathematics':<15}{'Statistics':<15}{'Database':<15}")
    for s in student:
        if student_id == s["student_id"]:
            print(f"{s['student_id']:<5}{s['name']:<20}{s['age']:<5}{s['department']:<25}{s['semester']:<15}{s['mark']['python']:<15}{s['mark']['mathematics']:<15}{s['mark']['statistics']:<15}{s['mark']['database']:<15}")
        else:
            print("Student Not Found..")
            continue



# validate integer value
def get_optional_int(prompt):
    value = input(prompt).strip()

    if value == "":
        return None

    try:
        return int(value)
    except ValueError:
        print("Please enter a valid integer.")
        return get_optional_int(prompt)


    
# function to check if there is new value
def check_change(current,new_value):
    return current if new_value is None else new_value

# update the data of student 
def update_Student():
    student = load_student()
    print( "╔"+"="*103 +"╗")
    print("║" + f"{'STUDENT RECORDS':^103}" + "║")
    print("╚" + "="*103 + "╝")
    student_id = get_int("\nEnter student id: ")
    if student_id is None:
        print("Student id is required..")
        return
    name = input("Enter new name: ").strip()
    name = name if name != "" else None

    age = get_optional_int("Enter new age (Enter to skip): ")
    department = input("Enter new department:").strip()
    department = department if department != "" else None
    semester = get_optional_int("Enter new semester (Enter to skip): ")
    python = get_optional_int("Enter new python's mark (Enter to skip): ")
    mathematics = get_optional_int("Enter new mathematics's mark (Enter to skip): ")
    statistics = get_optional_int("Enter new statistics's mark (Enter to skip): ")
    database = get_optional_int("Enter new database's mark (Enter to skip): ")

    check_record = None
    for s in student:
        if s["student_id"] == student_id:
            check_record = s
            break

    if check_record is None:
        print(f"No student record found of id {student_id}")
        return

    check_record['name'] = check_change(check_record['name'],name)
    check_record['age'] = check_change(check_record['age'],age)
    check_record['department'] = check_change(check_record['department'],department)
    check_record['semester'] = check_change(check_record['semester'],semester)
    check_record['mark']['python'] = check_change(check_record["mark"]["python"],python)
    check_record['mark']['mathematics'] = check_change(check_record["mark"]['mathematics'],mathematics)
    check_record['mark']['statistics'] = check_change(check_record["mark"]['statistics'],statistics)
    check_record['mark']['database'] = check_change(check_record["mark"]["database"],database)

    save_student(student)
    print(f"Student Record updated of id {student_id}.\n")
    print(f"{'ID':<5}{'Name':<20}{'Age':<5}{'Department':<25}{'Semester':<15}{'Physics':<15}{'Mathematics':<15}{'Statistics':<15}{'Database':<15}")
    print(f"{check_record['student_id']:<5}{check_record['name']:<20}{check_record['age']:<5}{check_record['department']:<25}{check_record['semester']:<15}{check_record['mark']['python']:<15}{check_record['mark']['mathematics']:<15}{check_record['mark']['statistics']:<15}{check_record['mark']['database']:<15}")    






# function to delete student
def delete_student():

    print( "╔"+"="*103 +"╗")
    print("║" + f"{'DELETE STUDENT RECORDS':^103}" + "║")
    print("╚" + "="*103 + "╝")
    student_data = load_student()
    if not student_data:
        print("\nStudent Record not availale")
        return
    student_id = get_optional_int("Enter Student id you want to delete (Enter to skip): ")

    if student_id is None:
        print("student id cannot be empyt ")
        return
    
    for s in student_data:
        if s["student_id"] == student_id:
            student_data.remove(s)
            print(f"Student Record removed of id {student_id}")
            save_student(student_data)
            break
    else:
        print(f"Student not found of id {student_id}")


        

# check marks
def check_status(mark):
    if mark < 40:
        return 'Fail'
    else:
        return 'Pass'  

# get average of marks
def get_average(marks,no_subj):
    if no_subj == 0:
        return 0
    return marks/no_subj
    
# function student record
def student_record():
    print( "╔"+"="*103 +"╗")
    print("║" + f"{'STUDENT RECORDS REPORT':^103}" + "║")
    print("╚" + "="*103 + "╝")

    student_data = load_student()
    
    if not student_data:
        print("\nStudent record is Empty")
        return

    subject = None
    Total_Marks = 0
    num_subject = 0
    Final_result = 'Pass'
    student_id = get_optional_int("\nEnter student id to get student record (Enter to skip): ")
    if student_id is None:
        print("student id is required..")
        return
    found_data = False
    for s in student_data:
        if s["student_id"] == student_id:
            found_data = True
            print("\nSTUDENT INFORMATION: ")
            print(f"{'Field':<20}{'Details':<35}")
            print(f"{'Student ID':<20}{s['student_id']:<30}")
            print(f"{'Name':<20}{s['name']:<30}")
            print(f"{'Department':<20}{s['department']:<30}")
            
            print("\nSubject-wise Performance\n")
            subject = s['mark']
            
            max_value = max(subject.values())
            min_value = min(subject.values())
            num_subject = len(subject)
            
            print(f"{'SUBJECT':<40}{'MARKS':<20}{'STATUS':<10}")
            for subj in subject:
                print(f"{subj:<40}{subject[subj]:<20}{check_status(subject[subj]):<10}")
                Total_Marks += subject[subj]
                if check_status(subject[subj]) == 'Fail':
                    Final_result = "Fail"
                    


            print("\n Academic Summary\n")
            print(f"Total Marks = {Total_Marks}/{num_subject*100} \t \t \t Average = {get_average(Total_Marks,num_subject):.2f}% ")
            print(f"Highest Marks = {max_value} \t \t \t Lowest Marks = {min_value}")
            print(f"Final Result \t \t \t \t {Final_result}")
            
    if found_data is False:
        print(f"Student not found of id {student_id}")
        return




# showing class statistics
def show_stat():
    student_data = load_student()
    if not student_data:
        print("Student Record is Empty")
        return
    Total_stud = len(student_data)
    Total_average = 0
    Final_result = None
    pass_student = 0
    Fail_student = 0
    top_list = None
    subject_data = {}

    for s in student_data:
        stud_marks = s['mark'] 
        stud_average = sum(stud_marks.values())/len(stud_marks)
        

        Total_average += stud_average
        
        
        Final_result = "Fail" if any( mark < 40 for mark in s['mark'].values()) else 'Pass'
        if Final_result == "Fail":
            Fail_student += 1
        else:
            pass_student += 1

        # for every subject statistics
       
        for subject, marks in s['mark'].items():
            if subject not in subject_data:
                subject_data[subject]=[]
            subject_data[subject].append(marks)
        for subject,marks in subject_data.items():
            max_val = max(marks)
            min_val = min(marks)
            average = sum(marks)/len(marks)
            print(subject,average,max_val,min_val)

    top_list = (sorted(student_data,key=lambda s: sum(s['mark'].values())/len(s['mark']) ,reverse=True))

    Total_average = Total_average/len(student_data)

    print(Total_average,stud_average)

    print(f"pass percentage \t {(pass_student/Total_stud)*100:.2f}%")
    print(f"fail percentage \t {(Fail_student/Total_stud)*100:.2f}%")
    print("\n Subject-wise Statistics\n")


    print("\nTop 3 Students\n")
    for stud in top_list[0:4]:
        print(stud['student_id'],stud['name'],stud['average'])
    


# main (student management system)
def main():
    run_system = True
    while run_system:
        # title wiriting with bordering
        print("╔" + "=" * 83 + "╗")
        print("║" + f"{'STUDENT MANAGEMENT SYSTEM':^83}" + "║")
        print("╚" + "=" * 83 + "╝")
        
        print(f"1. Add New Student")
        print(f"2. View all Student")
        print(f"3. Search Student")
        print(f"4. Update Student Information")
        print(f"5. Delete Student")
        print(f"6. Calculate Student Results")
        print(f"7. Display Class Statistics")
        print(f"8. Exit")

        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_student()
        elif choice == 2:
            view_student()
        elif choice == 3:
            search_Student()
        elif choice == 4:
            update_Student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            student_record()
        elif choice == 7:
            show_stat()
        elif choice == 8:
            run_system = False
        else:
            print("Invalid number")
            
main()



