"""
Q.1 Count Lines in a file

Write a program which accepts a file name from the user
and counts how many lines are present in 

 
"""
import sys
import os

def main():
    try:
       FileName = sys.argv[1]

       fobj= open(FileName,"r")
      # data=fobj.read()
      # fobj.close()
    
       count = 0
      
       for line  in fobj:  
                count = count + 1
       print(count)
       
           
       print(f"Total number of lines count {FileName}")

       fobj.close

        
        

       
    except FileNotFoundError:
        print("There is no such file")


if __name__ == "__main__":
    main()