line = "My laptop didn't die; it just started whispering 'save yourself' every time I opened another tab."
print(line)
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")




