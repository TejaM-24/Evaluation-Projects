with open("sample.txt", "w") as file:
    file.write("Hello, How are you?\n")
    file.write("Hope you are doing well!!\n")

with open("sample.txt", "r") as file:
    content = file.read()
    print("File content:\n", content)


try:
    with open("samples.txt", "r") as file:
        data = file.read()
        print(data)
except FileNotFoundError:
    print("Error: The file you are trying to open does not exist.")