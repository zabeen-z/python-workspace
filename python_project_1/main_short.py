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
  if((computer - you) == -1 or (computer - you)== 2):
    print("you lose")
  else:
    print("you win!😎")