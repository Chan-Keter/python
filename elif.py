#elif-used for testing multiple condition
"""
if..elif..else
if condition1:
    block of code to be executed if condition1 is true
elif condition2:
    block of code to be executed if condition2 is true
else:
    block of code to be executed if all conditions are false
"""
#a program that asks user for marks then prints the grade
#80-100-A
#70-80-B
#60-70-C
#50-60-D
#ELSE FAIL
marks=int(input("enter your marks"))
if marks>=80 and marks<=100:
    print("GRADE A")
elif marks>=70 and marks<80:
    print("GRADE B")
elif marks>=60 and marks<70:
    print("GRADE C")
elif marks>=50 and marks<60:
    print("GRADE D")
else:
    print("FAIL")
#A PROGRAM THAT ASKS AGE AND PRINTS
#18-30- YOUNG ADULT
#30-45-Adult
#45-65-Mature adult
#65-100-Elderly
#<18-baby
age=int(input("enter your age"))
if age>=18 and age<30:
    print("Young Adult")
elif age>=30 and age<45:
    print("Adult")
elif age>=45 and age<65:
    print("Mature Adult")
elif age>=65 and age<150:
    print("Elderly")
elif age<18:
    print("Baby")
else:
    print("Not Known")