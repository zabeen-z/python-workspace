#the game()function is a program let a user play a game and returns the score as an integer
# you need to read a file 'Hi-score.txt' which is either blank or contain  the previous
# high score. you need to write a program to update the file Hi-scorre whenever the game 
# function breaks the Hi-score

import random

def game():
    print("you are playing the game..")
    score = random.randint(1,62)    # randint=which returns the random nunber b/w 1,62
    # Fetch the hiscore
    with open("hiscore.txt") as f:
        hiscore = f.read() #if u read the file it will be in str form so u should do
        if(hiscore!=""):   #hiscore = int(hiscore)  to convert it in integer
            hiscore = int(hiscore)
        else:
            hiscore = 0

    print(f"your score:{score}")
    if(score>hiscore):
        #write this hiscore to the file
        with open("hiscore.txt","w") as f:
            f.write(str(score))
    return score 

game()
