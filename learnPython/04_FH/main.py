# Project 
# perform CRUD operation

# to read path we need to import an library -> Path
from pathlib import Path
import os

# creating one function in which i showing user how many files and folder
# exsists in my main folder

def readfileandfolder():
    # empty string give current directry path
    path = Path(' ')
    # recursive loop function read all the file and folder path and give u
    items = list(path.rglob("*")) #items will give all the list of files and folder present in that folder
    
    # in list we have index and value and if u want to save index and value sperately we use enumerate function
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")


# create file function
def createfile():
    try:
        readfileandfolder()
        name = input("please tell your file name:- ")
        # we include the name in path
        p = Path(name)
        if not p.exists() and p.is_file():
            with open(p,"w") as fs:
                data  = input("what you want to write in this file:- ")
                fs.write(data) #it will write the date in fs
            
            print("File created successfully")
        
        else:
            print("This file already exist")
    
    except Exception as err:
        print(f"An error occured as {err}")

# read file function
def readfile():
    try:
        readfileandfolder()
        name = input("please tell your file name:- ")
            # we include the name in path
        p = Path(name)
        if not p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            
            print("Readed successfully")
        
        else:
            print("The file doesnot exist")

    except Exception as err:
        print(f"error accoured as {err}")


# update file
def updatefile():
    try:
        readfileandfolder()
        name = input("please tell which file you want to update:- ")
            # we include the name in path
        p = Path(name)
        if not p.exists() and p.is_file():
            print("press 1 for changing your file name:-")
            print("press 2 for overwriting the data of your file:-")
            print("press 3 for appending some content in your file:-")

            res = int(input("tell your response:- "))

            if res == 1:
                name2 = input("tell your new file name")
                p2 = Path(name2)
                p.rename(p2)

            if res == 2:
                with open(p,'w') as fs:
                    data = input("tell what you want to write this is overwrite the data:- ")
                    fs.write(data)

            if res == 3:
                with open(p,'a') as fs:
                    data = input("tell what you want to append:- ")
                    fs.write(" "+data)
    
    except Exception as err:
        print(f"error occured as {err}")


# delete function
def deletefile():
    try:
        readfileandfolder()
        name = input("which file you want to delete:- ")
            # we include the name in path
        p = Path(name)
        if not p.exists() and p.is_file():
            # we use os  to remove file
            os.remove(name)
            print("file remove successfully")
        
        else:
            print("No such file exist")
    
    except Exception as err:
        print(f"an error occured as {err}")





# give permision to user to perfom operation
print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deletion a file")

# it will check the response coming from user

check = int(input("Please tell your response:- "))

# creating file condition
if check == 1:
    createfile()

# reading file
if check == 2:
    readfile()

# update file
# we will give 3 permisions -> 
# change file name,
# overwrite the data
# append krna

if check == 3:
    updatefile()


# delete file
if check == 4:
    deletefile()