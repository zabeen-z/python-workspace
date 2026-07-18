# create a class with class ATTRIBUTE a; create an object from it and set 'a' directly
# using object.a=0 Does this change the class attribute?

class Demo:
    a =4
o = Demo()
print(o.a)
o.a = 0
print(o.a)
print(Demo.a)
#No it does not change the class attribute
