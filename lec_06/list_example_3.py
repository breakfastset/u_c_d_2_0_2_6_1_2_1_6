sentence = "The supreme art of war is to subdue the enemy without fighting"

word_list = sentence.split()   # delimiter is white space
print(word_list)

for word in word_list:       # word is a local variable
    word = word.title()      # modifying word does not
    print(word)              # affect the list elements

print(word_list)

for i in range(len(word_list)):
    word_list[i] = word_list[i].title()  # refers to element
    print(word_list[i])

print(word_list)
print()
sorted_words = sorted(word_list)   # creates a sorted copy
print("sorted_words: ", sorted_words)
print("word_list: ", word_list)

word_list.reverse()    # reversing the list items
print("word_list after reverse: ", word_list)
word_list.sort(reverse=True)    # sort the actual list in descending order
print("word_list after reverse sorting: ", word_list)
print("Number of The(s): ", word_list.count("The"))
word_list.remove("The")   # will only remove the first instance of the word
print("word_list after removing 'The': ", word_list)
print()

new_words = ["this", "is", "the", "end", "is", "it", "or", "is", "it", "not"]
target = "is"
while target in new_words:
    new_words.remove(target)
print("new_words: ", new_words)


new_words = ["this", "is", "the", "end", "is", "it", "or", "is", "it", "not"]
index = 0
while index < len(new_words):
    if new_words[index] == target:
        new_words.pop(index)
    else:
        index += 1
print("new_words: ", new_words)


# split
# loop
# sort
# count
# remove
# in

# Local variable in for loop

# List Comprehension