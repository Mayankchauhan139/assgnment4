filename="output.txt"
user_input = input("Enter text to write to the file: ")
with open(filename, "w") as file:
    file.write(user_input+"\n")
print(f"\nData successfully written to {filename}.\n")
additional_input = input("Enter additional text to append: ")
with open(filename, "a") as file:
    file.write(additional_input+"\n")
print("\nData successfully appended.\n")

print(f"Final content of {filename}:")
with open(filename, "r") as file:
    print(file.read())

