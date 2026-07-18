class Employee:
    
    language= "py"  # This is a class attribute
    salary = 1200000 #This is a class attribute

zabeen = Employee()
zabeen.language="javaScript"  #This is an instance  attribute
print(zabeen.language,zabeen.salary)

# here in the above program first we gave the language= py
# and again we gave the zabeen.language =javaScript now in out put it will be print
# javaScript because it is instance attributr in python instance attribute will get more 
#  priority than a class attribute