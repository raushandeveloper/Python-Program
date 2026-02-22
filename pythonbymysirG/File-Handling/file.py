# try:
#     f=open("D:\\pythonbymysirG\\File-Handling\smple.txt","r")
# f.write("I like Black Color , \n But I love White Color")
# print("Data written successfully") 
#     print(f.readlines())
# except:
#     print("File not Available... plz create file first")
# else:
#     f.close()
#     print("File closed successfully")

# try:
#     with open("D:\\pythonbymysirG\\File-Handling\sample.txt") as f2:
#       with open("D:\\pythonbymysirG\\File-Handling\color.txt","w") as f3:
#         for line in f2:
#           f3.write(line)
#     print("Data written successfully")
# except:
#     print("File not Available... plz create file first")
# else:
#     f2.close()
#     print("File closed successfully")


# import os
# if os.path.exists("D:\\pythonbymysirG\\File-Handling\sample.txt"):
#     os.remove("D:\\pythonbymysirG\\File-Handling\sample.txt")
# else:
#     print("File not found")

# ----------------------------------------------------------------

# crate a empty file
# f=open("D:\\pythonbymysirG\\File-Handling\sample.txt","x")
# print(" Empty File created successfully")

# crate a file and write data into it
# f=open("D:\\pythonbymysirG\\File-Handling\sample.txt","w")
# f.write("I like Black Color , \n But I love White Color")
# print("Data written successfully")
# f.close()

# read data from file
f=open("D:\\pythonbymysirG\\File-Handling\sample.txt","r")
print(f.read())
f.close()
# read data from file line by line
f=open("D:\\pythonbymysirG\\File-Handling\sample.txt","r")
print(f.readlines())

# read data from file single line
f=open("D:\\pythonbymysirG\\File-Handling\sample.txt","r")
print(f.readline())

# copy data from one file to another file
try:
    with open("D:\\pythonbymysirG\\File-Handling\sample.txt") as f2:
      with open("D:\\pythonbymysirG\\File-Handling\colour.txt","w") as f3:
        for line in f2:
          f3.write(line)
    print("Data written successfully")
except:
    print("File not Available... plz create file first")
else:
    f2.close()
    print("File closed successfully")

    # delete a file
import os
if os.path.exists("D:\\pythonbymysirG\\File-Handling\colour.txt"):
    os.remove("D:\\pythonbymysirG\\File-Handling\colour.txt")
    print("File deleted successfully")
else:
    print("File not found")

    