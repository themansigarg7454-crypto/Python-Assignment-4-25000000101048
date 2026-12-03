# Q37. Demonstrate the use of global variables inside a function.

college = "UTU"


def show():
    print("Inside function :", college)


show()
print("Outside function:", college)
