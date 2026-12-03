# Q18. Write a function to check whether a number is prime.

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


for number in [2, 9, 13]:
    print(number, "is prime" if is_prime(number) else "is not prime")
