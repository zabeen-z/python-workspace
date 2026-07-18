#write a program to findout wether a file is identical &matches the content of another line

with open("this_copy.txt") as f:
  content1 = f.read()

with open("this.txt") as f:
  content2 = f.read()

if(content1 == content2):
  print("yes these files are identical")

else:
  print("No these files are not identical")
#################################################################

with open("poem.txt") as f:
  content3 = f.read()

with open("long.txt") as f:
  content4 = f.read()

if(content3 == content4):
  print("yes these files are identical")

else:
  print("No these files are not identical")