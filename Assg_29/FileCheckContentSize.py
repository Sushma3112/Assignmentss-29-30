import sys
import os
def main():
    try:
        fname1 = sys.argv[1]
        fname2 = sys.argv[2]

        Data1 = os.path.getsize(fname1)
        Data2 = os.path.getsize(fname2)

        if (Data1 == Data2):
            print("Display Success")
        else:
            print("Display Failure")
            
        print(Data1)
        print(Data2)

    except FileNotFoundError:
        print("There is no such file")

    finally:
        print("End Application")

if __name__ == "__main__":
    main()
    