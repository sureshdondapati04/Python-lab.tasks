try:
    file = open("output.txt", "w")
    file.write("Welcome to Python programming.")
    file.close()

    print("Text written successfully.")

except OSError:
    print("Error: Unable to write to the file.")
