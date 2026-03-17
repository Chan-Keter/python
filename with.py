with open('chrome.txt',"w") as x:
    x.write("supp gurll")
#read
with open('chrome.txt','r') as file:
    content=file.read()
    print(content)
