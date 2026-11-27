try:
    with open("sample.txt", "r") as file:
        content = file.read()

    with open("copy.txt", "w") as file:
        file.write(content)

    print("File copied successfully.")

except FileNotFoundError:
    print("Error: sample.txt not found.")

except OSError:
    print("Error: Unable to copy the file.")
