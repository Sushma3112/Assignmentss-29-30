"""
Q.4 Copy File contents into another File 

Write a program which accepts a file name from the user
* Firest file is an existing file
* Second file is a new file 
Copy all contents from the first file into second filt
"""
import sys
import os

def main():
    try:
       FileName1 = sys.argv[1]
       FileName2 = sys.argv[2]

       fobj= open(FileName1,"r")
       data=fobj.read()
       fobj.close()
    
       fobj1 = open(FileName2,"w")

       fobj1.write(data)

       #print(Ret)
       print(f"Content of {FileName1} copiy into {FileName2}")   
       #print(f"Display each line {FileName1} one by one")
       

    except FileNotFoundError:
        print("There is no such file")


if __name__ == "__main__":
    main()