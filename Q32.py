# Q32. Demonstrate variable-length arguments using *args.

def add_all(*args):
    print("Arguments:", args)
    return sum(args)


print("Sum:", add_all(1, 2, 3))
print("Sum:", add_all(10, 20, 30, 40, 50))
