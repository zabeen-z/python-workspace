#program to find wether a given post is talking about"harry" or not
#post = "hey harry bhai is good is very good and harry is great"

# if("harry" in post):
    # print("This post is talking about harry")


post2 = input("Enter the post:")


if("harry" in post2.lower()):#we used ".lower" bcz if you give output in Harry upper case also first it turn in 
                              #lowercase and give output 
    print("This post is talking about harry")


else:
    print("Not talking about harry")




