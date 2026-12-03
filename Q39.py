# Q39. Modify a global variable inside a function using the global keyword.

count = 0


def increase():
    global count
    count += 1


print("Before:", count)
increase()
increase()
print("After :", count)
