f = open("02_file.txt")

print(f.read())

f.close()

#this same can be written using "with statment"
# like this:
with open("02_file.txt") as f:
    print(f.read())

    '''
    you dont have to explicitly close the file
    no need to write f.close() to close the file it automatically close the file
    
    '''