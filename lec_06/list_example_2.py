birds = ["pigeon", "mynah", "crow", "koel", "hen", "hornbill", "peregrine"]

print(birds)
print(len(birds))  # 7
birds.append("kingfisher")  # add to the back of the list
print(birds)
birds.pop()     # remove from the back of the list
print(birds)
del birds[2]    # remove from list at index 2
print(birds)
birds.pop(2)    # remove from list at index 2 too
print(birds)
birds.insert(3, "asian openbill")    # insert at position 3
print(birds)

birds_2 = ["woodpecker", "kingfisher", "wagtail"]
birds_all = birds + birds_2    # concatenate 2 lists and form a new list
birds.extend(birds_2)    # concatenate to the original list
print("birds_all: ", birds_all)
print("birds: ", birds)



# Operations
# append
# pop
# del
# insert
# concatenate
# len



