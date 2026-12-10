f = open(
    "outputfile.txt",  # file
    "w",  # write mode
    encoding="utf-8"  # encoding
)

# write test data
f.write("line 1\nline 2\nline 3\n")

# properly close the file after writing.
f.close()

# re-open the file in read mode
f = open(
    "outputfile.txt",  # file
    "r",  # read mode
    encoding="utf-8"  # encoding
)

# read and store each line individually in a list
content = f.readlines()

# display read content and its data type
print(content)
print(type(content))  # <class 'list'>

# properly close the file after reading.
f.close()
