#write a program to calculate the grade of the student from the following scheme
# 90-100 = EX#  80 - 90 = a # 70 - 80 = b#    60-70 =  c #   50 - 60 = d # <50 = fail 
marks = int(input("Enter your marks:"))

if(marks<=100 and marks>=90 ):
    grade = "A++"
elif(marks>=80 and marks<=90 ):
    grade = "A"
elif(marks>=70 and marks<=80 ):
    grade = "B"
elif(marks>=60 and marks<=70 ):
    grade = "C"
elif(marks>=50 and marks<=60 ):
    grade = "D"
elif(marks<50 ):
    grade = "FAIL!"

print("your grade is:",grade)

