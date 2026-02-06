"""if statement
if-statement specifies a block of code to be executed if condition is true
if condition:block of code to executed if condition is true"""
x=20
if x<10:
    """if...else
    if condition:block code to be executed if condition is true
    else condition:block the condition to be executed if condition is false"""
    
    #a program that checks if a user is eligble to vote
age=12
if age>=18 : 
 print("you are eligble to vote")
else:
 print("you are not eligble to vote")
#a program that asks user for age and checks if they can drive
user_age=int(input("enter your age"))
if user_age>=18:
 print("you can drive")
else:
 print("you cannot drive")
#a program that asks user for the number and checks if
#the number is even or odd. hintevennumber%2==0
user_number=int(input("enter your number to check if even or odd"))
if user_number%2==0:
 print("even number")
else:
 print("odd number")
#a program that asks user for two numbers and prints the greater number
first_number=int(input("eneter first number"))
second_number=int(input("enter second number"))
if first_number>second_number:
 print("first is greater")
else:
 print("second is greater")
