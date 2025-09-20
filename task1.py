filename="sample.txt"
try:
    with open(filename, "r") as file:
        print("Reading file content:\n")
        for i,line in enumerate(file,start=1):
            print(f"line {i}: {line}",end="")
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")