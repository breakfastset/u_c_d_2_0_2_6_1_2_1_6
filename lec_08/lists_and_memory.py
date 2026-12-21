happy_things = ["party", "sleep", "travel", "exercising", "drink", "eat"]
happy_things_2 = happy_things

happy_things_3 = happy_things[:]
happy_things_4 = list(happy_things)
happy_things_5 = [x for x in happy_things]
happy_things_6 = [] + happy_things

happy_things[0] = "movies"
happy_things_2[1] = "nap"
happy_things_3[2] = "cruise"
happy_things_4[3] = "running"
happy_things_5[4] = "booze"
happy_things_6[5] = "tasting"

print(happy_things)
print(happy_things_2)
print(happy_things_3)
print(happy_things_4)
print(happy_things_5)
print(happy_things_6)