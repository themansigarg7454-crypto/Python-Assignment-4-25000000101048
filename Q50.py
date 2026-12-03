# Q50. Create a package with two modules and import functions from both.

from mypackage.arithmetic import add
from mypackage.greetings import greet

print(greet("Student"))
print("Sum:", add(15, 25))
