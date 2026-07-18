#write a program to mine a log file and find out wether it contains 'python'
# (we shouls simply findout that wether a long file containe a pythone )

with open("long.txt")as f :
  content = f.read()

if("python" in content):
   print("yes python is present")
else:
   print("python is not present")
