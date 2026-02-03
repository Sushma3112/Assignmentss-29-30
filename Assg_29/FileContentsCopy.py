
import sys
def main():
    try:
        rname =sys.argv[1]
        wname = sys.argv[2]

        frname = open(rname,"r")
        data = frname.read()

        fwname= open(wname,"w")

        #fwname.write("Jay Ganesh.......")
        fwname.write(data)

        frname.close()
        fwname.close()
        
        print(f"create file {rname} copy contents {rname} into {wname}")
       
    except  FileNotFoundError:
        print("Unable to open file as there is no such file")
        print("")

    finally:
        print("End Appliction")

   # 

if __name__ == "__main__":
    main()