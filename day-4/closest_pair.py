
def closest_pair(numbers):
    numbers.sort()
    smallest_difference = float('inf')

    for i in range(len(numbers) - 1):
        difference = numbers[i + 1] - numbers[i]

        if difference < smallest_difference:
            smallest_difference = difference
            pair = (numbers[i], numbers[i + 1])

    return pair


print(closest_pair([10, 25, 5, 80, 40]))
print(closest_pair([3, 8, 9, 15, 20]))
print(closest_pair([100, 200, 205, 400, 500]))
