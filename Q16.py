# Q16. Write a function to find the greatest among three numbers.

def greatest(a, b, c):
    if a >= b and a >= c:
        print("Greatest:", a)
    elif b >= c:
        print("Greatest:", b)
    else:
        print("Greatest:", c)


greatest(12, 45, 30)
