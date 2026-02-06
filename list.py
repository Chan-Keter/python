#list=used to store multiple elempents in a single variable
#list is ordered, changable and allows duplicates
students=["Johari","Sasha","Keter","Jane","Allison"]
mynums=[78,67,90,45,33]
print(students)
print(mynums)
print(type(students))
print(type(mynums))
#len()-length
print(len(students))
print(len(mynums))
#accessing list items
print(students[2])
print(students[0])
#modifying list item
print(students)
students[3]="Chantelle"
print(students)
#list methods,append(),remove(),pop()
#append-adds and item to the end
students.append("John")
print(students)
#remove - removes a specific item within your list
students.remove("John")
print(students)
#insert()-adds an element at specific index
students.insert(4,"lewis")
print(students)
#looping through a list
for x in students :
    print(x)