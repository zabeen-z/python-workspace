f = open("02_file.txt")

lines = f.readlines()
print(lines, type(lines))


# line1= f.readline()
# print(line1,type(line1))

# line2= f.readline()            # readline is used to read the single line
# print(line2,type(line2))

# line3= f.readline()
# print(line3,type(line3))

# line10= f.readline()
# print(line10 == "")
line = f.readline()
while(line != ""):
    print(line)
    line = f.readline()
    




f.close()