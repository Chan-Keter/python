#functions-perform a specific task
"""def functionname():
   block of code
"""
def demo():
    print("hello goodafternoon")
#calling the function
demo()
demo()
#another function
def greetings():
    print("Hello")
greetings()
#another function with parameter
def greetings(name):
    print("hello",name)
greetings("Keter")
#a function with multiple parameters
def studentInfo(first_name,age):
    print(f"hello{first_name} you are {age} years old")
#calling the function
studentInfo("Keter",18)
studentInfo("Ryan",16)
#function that calculates area of a rectangle l*w
def area(l,w):
     area=l*w
     print(f"the area of rectangle with length{l} and width{w} is {area}")
#calling the function
area(70,56)
area(10,56)
#function that calculates area of a circle .A=3.14*R*R
def areaofcircle(r,a=3.14):
    areaofcircle=a*r*r
    print(f"the area of a circle with radius{r} is {areaofcircle}")
areaofcircle(10)
areaofcircle(20)