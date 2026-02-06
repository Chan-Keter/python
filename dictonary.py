#dictonary-store data in key:value pairs
student={
    "name":"Keter",
    "age": 17,
    "course":"mit"
}
print(student)
print(type(student))
#accessing the values
print(student["name"])
print(student["course"])
#adding key:value
student["city"]="nairobi"
print(student)
#updating a value
student["course"]="cyber security"
print(student)
#accessing all keys.keys()
print(student.keys())
#values
print(student.values())
#items()
print(student.items())
#loop through all keys
for y in student.keys:
    print(y)
#loop through all values
for x in student.values:
    print(x)
#loop through all items
for x,y in student.items():
    print(x,":",y)