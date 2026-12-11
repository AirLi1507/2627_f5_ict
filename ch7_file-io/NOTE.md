# Chapter 7 File I/O

## Open File

```py
file = open(
  "myFile.txt", # File Name
  "r", # Mode
  encoding="utf-8" # Encoding
)
```

1. Open file using the built-in `open()` method.
2. Specify file by the first parameter. In this case: `"myFile.txt"`.
3. Specify the mode for opening the file.
  - `"r"` Read-only Mode. File can only be read.
  - `"w"` Write-only Mode. File can only be written.
  - `"a"` Append Mode. File can only be appended with new content.
4. Specify the file encoding. E.g, `"utf-8"` to use the UTF-8 unicode encoding system.

## Write File

```py
file.write("Content goes here!\nThis is line 2.\nLine 3...")
```

1. Call `.write()` method on the defined `file`.
2. Pass string content as parameter to write to the file.
  - _Note: Use `\n` to break line._

## Read File

```py
content = file.read()
```

The above example creates a new variable `content` and assign the value of calling the `.read()` method on `file` to it.

```py
content = file.readlines()
```

This example basically does the same thing as the previous example. However, the `.readlines()` method would read the file line by line, then return a list of strings of each line.

## Append to File

```py
file.append("This is a new line being appended to the file.")
```

In this example, `file` is opened in `"a"` (Append) mode, which any additional write would be appended to the end of the original content inside.

## Close File

```py
file.close()
```

After all manipulations we had on the `file`, we would definitely want to `.close()` it properly, in order to avoid any corruption or changes left un-saved.

## Check Whether the File Exists

```py
import os # import the built-in `os` library for filesystem I/O operations.

if os.path.exists("/path/to/file"):
  print("File exists.")
```

In addition, before opening the file, we could also check if the file exists, by calling `os.path.exists()` to see if the path to that specific file is valid.

## Conclusion

Overall, this chapter consists of fundamental file I/O operations in Python, primarily focusing on the built-in `open()` function and its methods. Although they are straightforward, revising them remains vital, as they play a key role in my upcoming School-Based Assignment (SBA) project.
