# Q36. Demonstrate the use of local variables inside a function.

def show():
    message = "I am a local variable"
    print(message)


show()
# message cannot be used here because it exists only inside show()
