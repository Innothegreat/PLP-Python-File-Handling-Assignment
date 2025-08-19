file = open('input.txt', 'r')
content = file.read()
print(content.upper())
file.close()

file = open('input.txt', 'w')
file.write("This is a new line of text.")
print("File written successfully.")
file.close()

try:
    file = open('input.txt', 'r')
    content = file.read()
    print(content.upper())
except:    
    print("The file was not found.")
finally:
    print("Execution completed.")
    file.close()