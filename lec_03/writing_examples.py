out_file = open("info.txt", "w")   # "w" means overwrite the contents of file
out_file.write("Hello how are you?\n")  # no newline by default
out_file.write("Nice to meet you!\n")
out_file.close()

# Expected output inside info.txt is
# Hello how are you?
# Nice to meet you!

name = input("Your name? ")
age = int(input("Age? "))
age = age + 1
# write   <name>,<age + 1> to the file
line = f"{name},{age}"
out_file_2 = open("contacts.txt", "a")   # append is to add on to the file
out_file_2.write(line + "\n")
out_file_2.close()