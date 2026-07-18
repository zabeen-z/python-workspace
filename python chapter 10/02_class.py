class Employee:
    
    language= "py"  # This is a class attribute
    salary = 1200000 #This is a class attribute

zabeen = Employee()
zabeen.name="zabeen"  #This is an instance  attribute
print(zabeen.name,zabeen.language,zabeen.salary)

rohan = Employee()
rohan.name="rohan rao robbin"
print(rohan.name,rohan.salary,rohan.language)

# here  name is instance attribute and salary and languages are class attribute as they 
# directly belongs to the class