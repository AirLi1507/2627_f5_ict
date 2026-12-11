f = open(
    "outputfile.txt",  # file
    "r",  # read mode
    encoding="utf-8"  # encoding
)

# assign file content to a variable
content = f.read()

# display read content and its data type
print(content)
print(type(content))  # <class 'str'>

# properly close the file after reading
f.close()
