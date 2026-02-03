
import sys
import os


"""
Q.2 Count Words in a file

Write a program which accepts a file name from the user
and counts total number of words in that file
 
"""
def main():
    try:
       FileName = sys.argv[1]

       fobj= open(FileName,"r")
      # data=fobj.read()
      # fobj.close()
    
       count = 0
      
       for line  in fobj:  
            words = line.split()
            count = count + len(words)
       print(count)
       print(f"Total number of words count {FileName}")
       fobj.close

        
        
    
       
    except FileNotFoundError:
        print("There is no such file")


if __name__ == "__main__":
    main()