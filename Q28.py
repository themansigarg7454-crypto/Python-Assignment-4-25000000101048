# Q28. Write a function to calculate simple interest using arguments and return.

def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


print("Simple Interest:", simple_interest(5000, 6, 3))
