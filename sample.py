value = float(input("Enter any number: "))

if value > 0:
    print("The number is positive.")
elif value < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

for i in range(1,20):
    print(i)
34
i=1
while i<=10:
    i = i+1
    print(i)

with open("sample.txt", "w") as file:
    file.write("Hello, How are you?\n")
    file.write("Hope you are doing well!!\n")

with open("sample.txt", "r") as file:
    content = file.read()
    print("File content:\n", content)
