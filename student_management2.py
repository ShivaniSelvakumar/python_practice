# ================= STUDENT CLASS =================

class Student:

    def __init__(self, name, roll, marks, courses):
        self.name = name
        self.roll = roll
        self.__marks = marks.copy()
        self.courses = courses.copy()

    # Getter
    @property
    def marks(self):
        return self.__marks.copy()

    # Setter
    @marks.setter
    def marks(self, new_marks):
        if all(0 <= mark <= 100 for mark in new_marks):
            self.__marks = new_marks.copy()
        else:
            raise ValueError("Marks must be between 0 and 100")

    def display(self):
        print("\nName:", self.name)
        print("Roll:", self.roll)
        print("Marks:", self.marks)
        print("Courses:", self.courses)

    def cal_total(self):
        total = 0
        for mark in self.marks:
            total += mark
        return total

    def cal_avg(self):
        if len(self.marks) == 0:
            return 0

        total = self.cal_total()
        count = len(self.marks)
        return total / count

    def check_total(self):
        for mark in self.marks:
            if mark < 40:
                return False
        return True

    # Parent method
    def display_result(self):
        if self.check_total():
            print("Result: PASS")
        else:
            print("Result: FAIL")


# ================= SCHOLARSHIP STUDENT =================

class ScholarshipStudent(Student):

    def __init__(self, name, roll, marks, courses):
        super().__init__(name, roll, marks, courses)

    def scholarship(self):
        avg = self.cal_avg()

        if avg >= 90:
            return "50%"
        elif avg >= 80:
            return "30%"
        elif avg >= 70:
            return "10%"
        else:
            return "No Scholarship"

    # Method Overriding
    def display_result(self):
        super().display_result()
        print("Scholarship:", self.scholarship())


# ================= CUSTOM EXCEPTION =================

class DuplicateRollException(Exception):
    pass


# ================= STUDENT MANAGEMENT SYSTEM =================

student = {}


# 1. ADD STUDENT

def add_student():

    try:
        name = input("Enter name: ")
        roll = int(input("Enter roll number: "))

        if roll in student:
            raise DuplicateRollException("Roll number already exists!")

        n = int(input("Enter number of subjects: "))

        marks = []

        for i in range(n):
            mark = int(input(f"Enter mark {i+1}: "))

            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

            marks.append(mark)

        c = int(input("Enter number of courses: "))

        courses = []

        for i in range(c):
            course = input(f"Enter course {i+1}: ")
            courses.append(course)

        s = Student(name, roll, marks, courses)

        student[roll] = s

        print("Student added successfully!")

    except ValueError as e:
        print("Invalid input:", e)

    except DuplicateRollException as e:
        print(e)


# 2. ADD SCHOLARSHIP STUDENT

def add_scholarship_student():

    try:
        name = input("Enter name: ")
        roll = int(input("Enter roll number: "))

        if roll in student:
            raise DuplicateRollException("Roll number already exists!")

        n = int(input("Enter number of subjects: "))

        marks = []

        for i in range(n):
            mark = int(input(f"Enter mark {i+1}: "))

            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

            marks.append(mark)

        c = int(input("Enter number of courses: "))

        courses = []

        for i in range(c):
            course = input(f"Enter course {i+1}: ")
            courses.append(course)

        s = ScholarshipStudent(name, roll, marks, courses)

        student[roll] = s

        print("Scholarship student added successfully!")

    except ValueError as e:
        print("Invalid input:", e)

    except DuplicateRollException as e:
        print(e)


# 3. DISPLAY ALL STUDENTS

def display_all():

    if not student:
        print("No students available!")
        return

    for s in student.values():

        s.display()

        print("Total:", s.cal_total())
        print("Average:", s.cal_avg())

        s.display_result()

        print("------------------------")


# 4. SEARCH STUDENT

def search_student():

    try:
        roll = int(input("Enter roll number: "))

        if roll not in student:
            raise ValueError("Student not found!")

        s = student[roll]

        s.display()
        print("Total:", s.cal_total())
        print("Average:", s.cal_avg())

        s.display_result()

    except ValueError as e:
        print(e)


# 5. TOP PERFORMERS

def top_performer():

    result = [
        s for s in student.values()
        if s.cal_avg() > 75
    ]

    if not result:
        print("No top performers!")
    else:
        print("\nTOP PERFORMERS")

        for s in result:
            print(f"{s.name} - {s.cal_avg()}")


# 6. PASSED STUDENTS

def passed_student():

    result = [
        s for s in student.values()
        if s.check_total()
    ]

    if not result:
        print("No students passed!")
    else:
        print("\nPASSED STUDENTS")

        for s in result:
            print(s.name, s.roll)


# 7. DISPLAY STUDENT NAMES

def stu_names():

    result = [
        s.name.upper()
        for s in student.values()
    ]

    if not result:
        print("No students available!")
    else:
        print("\nSTUDENT NAMES")

        for name in result:
            print(name)


# ================= MENU =================

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM 2.0 =====")
    print("1. Add Student")
    print("2. Add Scholarship Student")
    print("3. Display All Students")
    print("4. Search Student")
    print("5. Display Top Performers")
    print("6. Display Passed Students")
    print("7. Display All Student Names")
    print("8. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            add_scholarship_student()

        elif choice == 3:
            display_all()

        elif choice == 4:
            search_student()

        elif choice == 5:
            top_performer()

        elif choice == 6:
            passed_student()

        elif choice == 7:
            stu_names()

        elif choice == 8:
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid menu option!")