#program to wether the student is passed or fail it requires total 40% and atleasst 33%
#in each subject 

marks1 = int(input("Enter Marks 1:"))
marks2 = int(input("Enter Marks 2:"))
marks3 = int(input("Enter Marks 3:"))

#check for total percentage

total_percentage = (marks1 + marks2 + marks3)/300*100


if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("you are pass",total_percentage)
else:
    print("you faild try again next year!",total_percentage)

