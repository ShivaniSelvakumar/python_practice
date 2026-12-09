class Student:
    def __init__(self,name,roll,marks,courses):
        self.name = name
        self.roll = roll
        self.__marks = marks.copy()
        self.courses = courses.copy()


    @property
    def marks(self):
        return self.__marks


    @marks.setter
    def marks(self,new_marks):
        if all(mark>0 and mark<=100 for mark in new_marks):
            self.__marks = new_marks.copy()


    def display(self):
        print("name:",self.name)
        print("roll:",self.roll)
        print("marks:",self.__marks)
        print("courses:",self.courses)


    def cal_total(self):
        total = 0
        for mark in self.__marks:
            total += mark   
        return total


    def cal_avg(self):
       total= self.cal_total()
       count = len(self.__marks)
       avg = total/count
       return avg


    def check_total(self):
        for mark in self.__marks:
            if mark < 40:
                return False
        return True

    
class ScholarshipStudent(Student):
    

    
