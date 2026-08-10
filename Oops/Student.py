class Student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age =age
        self.marks = marks

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Marks:",self.marks)
        print("Grade:",self.getGrade(self.marks))

    def getGrade( self,marks):
        if self.marks>=90:
            return "A"
        elif self.marks>=80:
            return "B"
        elif self.marks>=70:
            return "C"
        elif self.marks>=60:
            return "D"
        else:
            return "F"

s1 =Student("Shiva",22,80)
s1.display()