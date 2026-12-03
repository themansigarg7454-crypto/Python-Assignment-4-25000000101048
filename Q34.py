# Q34. Write a function that returns the number of uppercase and lowercase characters.

def count_case(text):
    upper = 0
    lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    return upper, lower


u, l = count_case("Hello World Python")
print("Uppercase:", u)
print("Lowercase:", l)
