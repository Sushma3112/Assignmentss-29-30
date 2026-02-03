

def main():
    try:

        fobj = open("Demo.txt","w")

        fobj.write("Jay Ganesh.......")
        
        print(f"Display contents of {fobj.name} on the console")
        fobj.close()
    except  FileNotFoundError:
        print("Unable to open file as there is no such file")
        print("")

    finally:
        print("End Appliction")

   # 

if __name__ == "__main__":
    main()