# Q38. Demonstrate local and global variables having the same name.

x = 100  # global


def show():
    x = 20  # local
    print("Local x :", x)


show()
print("Global x:", x)
