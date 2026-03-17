#class is a blueprint for creating objects
#object-is an vinsance of a class
class student:
#constructor
#runs automatically when and object is printed
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course
    def __str__(self):
        return f"The student name is {self.name} and age is {self.age} : course is {self.course}"
    def get_email(self):
        return f"{self.name}@keter.ac.ke"
#create an object
#object is an instance of a class
#objectname=classname(values)
student1=student("Keter",18,"Phython")
print(student1)
student2=student("Sasha",18,"Business Math")
print(student2)
#call our function
print(student1.get_email)
print(student2.get_email)