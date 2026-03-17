#module-python file that contains python code, it may have functions, variables, e.t.c that you want to include in your file
#import the module
import math
import random
import datetime
print(math.sqrt(25))
print(math.pi)
print(math.floor(3.46))
print(math.ceil(3.46))
#generate int btwn 5-14
print(random.randint(5,14))
#generating random number between 0-1
print(random.random())
#generate random date and time
print(datetime.datetime.now())
x=datetime.datetime.now()
print(x.year)
print(x.month)
print(x.hour)
