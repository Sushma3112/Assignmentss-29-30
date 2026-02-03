"""
Q.3 Display File Line by Line

Write a program which accepts a file name from the user
and displays the contents of the file line by line on the screen
"""
import sys
import os

def main():
    try:
       FileName = sys.argv[1]

       fobj= open(FileName,"r")
      # data=fobj.read()
      # fobj.close()
    
       
      # Line by Line means one by one iterate
       for line  in fobj:  
            
            print(line)
       print(f"Display each line {FileName} one by one")
       fobj.close

        
        
    
       
    except FileNotFoundError:
        print("There is no such file")


if __name__ == "__main__":
    main()