#Program to count the number of lines in this file 
# Opening a file
file = open("BMW.txt", "r")
Counter = 0

#REading from file
Content = file.read()
#splitting the content into lines
# and storing them in a list
CoList = Content.split("\n")
print(CoList)
Counter=len(CoList)

print("This is the number of lines in the files.")
print(Counter)