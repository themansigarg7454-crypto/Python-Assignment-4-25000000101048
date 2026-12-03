# Q40. Local variables with the same name in two different functions.

def first():
    value = 10
    print("value in first() :", value)


def second():
    value = 50
    print("value in second():", value)


first()
second()
first()  # second() did not change the variable of first()
