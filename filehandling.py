#open(filename,mode)
#mode-r-read,w-write,a-apend,x-create
x=open("demo.txt",'w')
x.write("This is Phython file handling")
x.close()
#append
y=open("demo.txt",'a')
y.write('\nThis is some appended text')
y.close()
z=open('demo.txt','r')
print(z.read())
z.close()
#x
file=open("example.txt",'x')
file.write("hello,python")
file.write("this is python")
file.close()