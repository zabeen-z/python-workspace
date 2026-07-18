#write a program to find out the line number where python is present from question 6.
# (to find out in which line the word python is) 


line = 1
with open("long.txt")as f :
  lines = f.readlines()

lineno =1
for line in lines:
   if("python" in line):
    print(f"yes python is present.line no:{lineno}")
   break
   line +=1
else:
   print("python is not present")


