
def find_largest(numbers):
    largest = numbers[0]

    for number in numbers:
        if number > largest:
            largest = number

    return largest


my_numbers = [10, 25, 5, 80, 40]

result = find_largest(my_numbers)

print("The largest number is:", result)
