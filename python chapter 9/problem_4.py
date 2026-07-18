#A file contains a word "donkey" multiple times. you need to write program
#  which replace this word with ##### by updating the same file


word = "Donkey"

with open("03_file.txt", "r") as f:
    content = f.read()

contentNew = content.replace(word, "#####")

with open("03_file.txt", "w") as f:
    f.write(contentNew)