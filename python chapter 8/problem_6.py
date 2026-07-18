#write a python program function which converts inches to cms
def inch_to_cms(inch):
    return inch * 2.54 #to convert inches to cms we multiply 2.54
n = int(input("Enter value in inches: "))
print(f"the corresponding value in cms is inches {inch_to_cms(n)}")