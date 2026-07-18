#write a program to greet all the person names stored in a lisrt "l" and which starts with S

l = ["harry","Soham","Afreen","firdous","Shakira","Sameena","zabeen","zara","zaid"]

for name in l:
    if(name.startswith("z")): #this line is the most important 
        # startswith() is a string method used to check whether a string begins with a specific word,
        print(f"Hello  {name}")