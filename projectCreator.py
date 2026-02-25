import os


def main():
    eingabe = input()
    x = eingabe
    path = rf"D:\Python VSCode\{x}"
    try:
        os.mkdir(path)
    except FileExistsError:
        print("Existiert schon!")
        return
    
    files = ["idea.txt", "main.py", "test.py"]

    for file in files:
        file_path = os.path.join(path,file)
        open(file_path, "x").close()



if __name__ == '__main__':
    main()

