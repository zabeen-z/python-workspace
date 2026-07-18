class Employee:
    
    language= "py"  # This is a class attribute
    salary = 1200000 

    def getInfo(self):
        print(f"The language is {self.language}.The salary is {self.salary}")
    @staticmethod #does not use self parameter
    def greet():
        print("Good Morning")


zabeen = Employee()
zabeen.language="javaScript"
# attribute      
zabeen.getInfo()
zabeen.greet()

