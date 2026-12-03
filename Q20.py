# Q20. Write a function to reverse a given string.

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result


print(reverse_string("Python"))
