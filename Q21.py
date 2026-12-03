# Q21. Write a function to calculate the sum of digits of a number.

def sum_of_digits(n):
    n = abs(n)
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


print("Sum of digits of 9875:", sum_of_digits(9875))
