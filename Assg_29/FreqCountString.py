import sys

def main():
  
    try:
        fname = sys.argv[1]
        str = sys.argv[2]

        count = 0

        fobj = open(fname,"r")
        data = fobj.read()
        fobj.close()

        freq = data.split()

        for ch in freq:
            if(ch == str):
                count = count + 1

        print(f"how many count Marvellous {count}")

       
               
    except FileNotFoundError:
        print("There is no such file")

    finally:
        print("End Application")

if __name__ == "__main__":
    main()
    