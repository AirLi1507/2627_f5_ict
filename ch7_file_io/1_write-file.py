# 1. open file in write mode using `open()` function
f = open(
    "outputfile.txt",  # file
    "w",  # write mode
    encoding="utf-8"  # encoding
)

# 2. write file using the defined file `f` and .write() method
f.write("Hello, world!\n")

# 3. properly close the file after writing
f.close()
