#creating a class "programmer" for storing information of a 
# few programmers working at microsoft

class programmer:
    company = "Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name
        self.salary=salary
        self.pin=pin
p = programmer("zabeen",1200000,5226)
print(p.name,p.salary,p.pin)
r = programmer("rohan",1100000,2479)
print(r.name,r.salary,r.pin)
s = programmer("sruthi",1000000,5426)
print(s.name,s.salary,s.pin)