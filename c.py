numbers.remove(3)
print(numbers)
numbers = [1, 2, 3, 4, 5]


numbers.remove(10)  # This will raise a ValueError since 10 is not in the list


print(numbers)


numbers = [1, 2, 3, 4, 5]
try:
    numbers.remove(10)
except ValueError:
    print("Value 10 not found in the list.")