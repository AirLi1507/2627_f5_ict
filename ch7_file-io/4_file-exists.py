# import os library for filesystem operations
import os

# check if path to a specific file exists
if os.path.exists("outputfile.txt"):
    print("The file exists.")
else:
    print("The file does not exist.")
