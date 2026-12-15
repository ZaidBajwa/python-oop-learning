class  Student:
    school = "Wisdom"
    def __init__(self, name , fName):
         self.name = name
         self.fName = fName
         

s1 = Student("Zaid" , "Ahmed")
print(s1.name , s1.fName , Student.school )