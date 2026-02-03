"""
Q.5 Search a word in file 

Write a program which accepts a file name from the user
and checks whether that word is present the file or not
"""
import sys
import os

def main():
    try:
       FileName1 = sys.argv[1]
       wordName = sys.argv[2]

       fobj= open(FileName1,"r")
       
       
       for word in fobj:
            words = word.split()
            if wordName in words:
               print("Word is present")
               break
            else:
               print("Not present") 
               break
       fobj.close()

       
       #print(f"Content of {FileName1} copiy into {FileName2}")   
       #print(f"Display each line {FileName1} one by one")
       

    except FileNotFoundError:
        print("There is no such file")


if __name__ == "__main__":
    main()