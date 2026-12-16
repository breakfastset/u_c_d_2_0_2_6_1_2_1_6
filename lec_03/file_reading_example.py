
in_file = open("instructions.txt", "r")

first_char = in_file.read(1)
print("First char: ", first_char)  # T
next_two_chars = in_file.read(2)
print("Next two chars: ", next_two_chars) # he
rest_of_first_line = in_file.readline()
print("Rest of first line: ", rest_of_first_line) # Kuando Light

position = in_file.tell()   # where are we now?
print("Position in file: ", position)
second_line = in_file.readline()
third_line = in_file.readline()    # single string
print("Second line: ", second_line)
print("Third line: ", third_line)

rest_of_instructions = in_file.read()  # read all
print("Rest of instructions: ", rest_of_instructions)

more_instructions = in_file.read(1000)  # read beyond the contents
print(f"More instructions: [{more_instructions}]")

in_file.seek(0)   # go back to start
lines = in_file.readlines()   # read entire file as list of strings
print("Lines:\n", lines)

in_file.close()   # always close the file after use
