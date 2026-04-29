file_name = "example.txt"

f = open(file_name, "w")
f.write("This is the first line.\n")
f.write("This is the second line.\n")
f.close()

f = open(file_name, "a")
f.write("This line was appended.\n")
f.close()

f = open(file_name, "r")
content = f.read()
print(content)
f.close()