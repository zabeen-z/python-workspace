'''
1 for snake
-1 for water
0 for gun
'''
import random
computer = random.choice([-1,0,1])
youstr = input("enter your choice:")
youDict = {"snake":1, "water":-1, "gun":0 }
reverseDict = {1:"snake", -1:"water", 0:"gun" }

you = youDict[youstr]
print(f"you chose {reverseDict[you]}\ncomputer chose{reverseDict[computer]}")


if(computer == you ):
    print("Its a  draw")


else:
  if (computer == -1 and  you == 1): #-2  -1(-1)=-2  (computer - you)
     print("you win")

  elif(computer == -1 and you == 0): # -1  (-1-0=-1)  (computer - you)
     print("you lose!")
  elif(computer == 1 and you == -1): # 2   1-(-1)=2   (computer - you)
    print("you lose!")
  elif(computer == 1 and you ==0):   # 1  (1-0=1)    (computer - you)
      print ("you WIn!")
  elif(computer == 0 and you == -1):  #1  0-(-1)=1   (computer - you)
     print("you Win!")
  elif(computer == 0 and you == 1):   #-1  0-(1)=-1 ✨here there is a logic that -
                                     # -2 and 1 numbers are wining and -1 and 2 numbers are
     print("you Lose!")              #losing soyou can write the code by writing few code lines
                                      #given in nnext file
  else:
     print("something went wrong!")

  



