#inheritance a child class inherits attributes and methods from parent
#super/parent class
class Animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def speak(self):
        return f"Hello"
    def supermethod(self):
        return f"Hello form a method in superclass"
class Dog(Animal):
#child/sub class
#child Dog(Animal):
    def speak(self):
        return f'bark bark'
    def chrome(self):
        return f'Hello from a method in dog class'

#create a dog object
mydog=Dog("Bob",9)
print(mydog.name)
#call in super method
print(mydog.speak())
#overidding method
print(mydog.supermethod())
#calling our own method
print(mydog.chrome())


class Cat(Animal):
#child/sub class
#child Cat(Animal):
    def speak(self):
        return f'Meow Meow'
#create my cat object
mycat=Cat("Cheez",5)
#call the speak sound
print(mycat.speak())
#call the supermethod
print(mycat.supermethod())