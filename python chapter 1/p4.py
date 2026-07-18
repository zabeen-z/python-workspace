import os # we have written this code by using chatgpt

# Specify the directory path (use '.' for current directory)
directory = '.'

# Get and print all files and folders in the directory
contents = os.listdir(directory)

print("Contents of the directory:")
for item in contents:
    print(item)
    # hello this is the comment 