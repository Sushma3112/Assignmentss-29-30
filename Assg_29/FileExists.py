import os
def main():
    cureentDirectory = input("Enter the directory: ")
    os.path.exists(cureentDirectory)

    print(f"Display wether {cureentDirectory} exists or not")


if __name__ == "__main__":
    main()