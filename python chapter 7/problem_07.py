''' question to print these stars
for n = 3 
  *   
 ***
*****
 '''

n = int(input("Enter the number"))
for i in range(1,n+1):
 print(" "*(n-i))
 print("*"*(2*i-1),end="") # (end= ""),print statment by default gives a new line if we "don't"
#  want a new line we use this (end="")it is a argument of print statment
 print("") #this line is used to for print in new line bcz print default gives new line
   #(2*i-1) it is used to print odd number series like:
'''
  * = 1
  *** = 3
  ***** = 5

'''                                      
                

