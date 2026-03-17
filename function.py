#function with return keyword return a value
#fuction that adds two numbers
def addTwoNumbers(a,b):
    sum=a+b
    return sum
#calling the function and storing the returned value in a variable
result=addTwoNumbers(30,50)
print("The sum is",result)
#wat 2
print(addTwoNumbers(20,20))
#function that multiplies three numbers
def multiplythreenumbers(c,d,e):
    multiply=c*d*e
    return multiply
result=multiplythreenumbers(10,10,10)
print("The multiplication is",result)
#function that checks if the number is even or odd
def evenorodd(num):
    if num%2==0:
        print(num,"is an even number")
    else:
        print(num,"is an odd  number")
#get user input
num=int(input("enter a number to check if even or odd"))
#calling the function
evenorodd(num)
#function that finds maximumof two numbers
def maximum(x,y):
    return max(x,y)
print(maximum(10,11))
