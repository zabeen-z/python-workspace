#write a program to read the text from a given file 'poems.txt' and find out whether it 
# contain the word "twinkel"

f = open("poem.txt")
content= f. read()
if("twinkel"in content):
    print("The word twinkel is present in the content")
else:
    print("the word twinkel is not present in the content")

f.close()
