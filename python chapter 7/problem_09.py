# write the to print the following pattern
'''
***
* *    for n = 3
***
'''
n = int(input("Enter the number"))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n)
    else:
        print("*",end="")
        print(" "* (n-2),end="")#(n-2) is used print spaces in line 2 in above pattern
        print("*",end="")
        print("")