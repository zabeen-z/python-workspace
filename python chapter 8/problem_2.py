#write a program using function to convert celsius to fahrenheit
# c = 5*(f-32)/9 - fornula of fahrenheit
def f_to_c(f):
    return 5*(f-32)/9


f = int(input("Enter temperature in F:"))
c = f_to_c(f)
print(f"{round(c,2)} °C") #copy the degree symbol fron chatgpt
                        #here in above function we have used "round" function and written 2
                       #it gives two decimal numbers after point .