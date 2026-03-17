class employee:
    def __init__(self,firstname,lastname,department,salary):
        self.firstname=firstname
        self.lastname=lastname
        self.department=department
        self.salary=salary
    def __str__(self):
        return f"The employee's name is {self.firstname},{self.lastname} in the {self.department} department and earns a salary of {self.salary}"
    def __annual_salary__(self):
        return f"{self.salary*12}"
    def __fullname__(self):
        return f"{self.firstname}{self.lastname}"
    
#create an object
emp1=employee("Keter","Ryan","Finance",20000)
print(emp1)
print(f"{emp1.firstname} salary is {emp1.__annual_salary__()}")

emp2=employee("Chantelle","Julia","HR",30000)


