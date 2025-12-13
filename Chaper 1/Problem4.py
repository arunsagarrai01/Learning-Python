import os

# Specify the path of the directory you want to list
# Use '.' for the current working directory
directory_path = "/"

# Get the list of all files and directories
contents = os.listdir(directory_path)

# Print each item in the directory
for item in contents:
    print(item)
