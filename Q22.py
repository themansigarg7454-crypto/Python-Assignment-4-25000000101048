# Q22. Write a function to find the largest element in a list.

def find_largest(numbers):
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest


print("Largest:", find_largest([14, 88, 23, 5]))
