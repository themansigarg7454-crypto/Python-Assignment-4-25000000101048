# Q19. Write a function to check whether a string is a palindrome.

def is_palindrome(text):
    text = text.lower()
    return text == text[::-1]


for word in ["Madam", "Python"]:
    print(word, "->", "Palindrome" if is_palindrome(word) else "Not a palindrome")
