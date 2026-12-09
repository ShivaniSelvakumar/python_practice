Students = {}


def add_stu():
    mark = []
    course =[]
    print("enter student details:")
    name = input("enter name:")
    roll = int(input("enter roll number:"))
    for i in range(3):
        m = int(input(f"mark{i+1}:"))
        mark.append(m)
    for i in range(2):
        subject = input(f"course{i+1}:")
        course.append(subject)
    Students[roll]={
        "name":name,
        "marks":mark,
        "courses":course
    }
    print("student added successfully!")
    

def display():
    for roll, details in Students.items():
        print("\nRoll Number:", roll)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("Courses:", details["courses"])
        print("----------------------------")


def search():
    roll = int(input("Enter roll to search: "))

    if roll in Students:
        print("Student found!")

        print(f"""
        ######## Student Details ########
        Roll Number: {roll}
        Name: {Students[roll]["name"]}
        Marks: {Students[roll]["marks"]}
        Courses: {Students[roll]["courses"]}
        """)

    else:
        print("Student not found")
        

def cal_avg():
    print(""" 1. class average
              2.student average""")
    choice = int(input("enter choice(1/2):"))
    match choice:
        case 1:
            total =0
            count =0
            for roll, details in Students.items():
                total += sum(details["marks"])
                count += len(details["marks"])

            if count > 0:
                avg = total / count
                print("Overall class average:", avg)
            else:
                print("No student records found")
        case 2:
            roll= int(input("enter Student roll number:"))
            if roll in Students:
                total = sum(Students[roll]["marks"])
                count = len(Students[roll]["marks"])
                avg = total/count
                print("Student name:", Students[roll]["name"])
                print("Total marks:", total)
                print("Average:", avg)
            else:
                print("Student not found ")        
            

def find_courses():
    
    courses = set()

    for roll, details in Students.items():
        for subject in details["courses"]:
            courses.add(subject)

    print("Unique courses:", courses)


def find_total(i):
    total = sum(Students[i]["marks"])
    return total


def find_tpr():
    mark_list = []

    for roll in Students:
        total = find_total(roll)
        mark_list.append((total, Students[roll]["name"]))

    mark_list.sort(reverse=True)

    if len(mark_list) > 0:
        tpr_mark, tpr_name = mark_list[0]

        print("Topper name:", tpr_name)
        print("Highest total marks:", tpr_mark)
    else:
        print("No student records found")


while True:        
    print(""" 
    ========== Student Record Management ============
    1.Add student
    2.Display all students
    3. search student
    4. calculate average
    5.Display unique courses
    6.Find topper
    7.Exit
    """)
    choice = int(input("enter choice(1-7):"))
    match choice:
        case 1:
            add_stu()
        case 2:
            print("******students********")
            display()
        case 3:
            search()
        case 4:    
            cal_avg()
        case 5:
            find_courses()
        case 6:
            find_tpr()    
        case 7:
            print("exiting program !")
            break
        case _:
            print("enter valid choice ")
