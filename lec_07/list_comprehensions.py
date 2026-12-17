# list comprehension creates a new list to collect items from an existing list or iterable
# based on criteria
# new_list = [x for x in old_list if <criteria>]

fruits = ["apple", "banana", "cherry", "durian", "grape", "mango", "mangosteen", "pomegranate"]

# names of fruits that are at least 6 characters
# 1. Typical for-loop without using list comprehension
long_fruits = []
for fruit in fruits:
    if len(fruit) >= 6:
        long_fruits.append(fruit)
print(long_fruits)

# 2. Using list comprehension
long_fruits_2 = [x for x in fruits if len(x) >= 6]
print(long_fruits_2)

# 3. Collect fruits with letter 'm' in the name and make it uppercase
uppercase_fruits_with_m = [x.upper() for x in fruits if 'm' in x]
print(uppercase_fruits_with_m)

# 4. Collect words 'short' for strings of length < 6 , 'long' otherwise
fruit_name_statuses = ['short' if len(x) < 6 else 'long' for x in fruits]
print(fruit_name_statuses)




