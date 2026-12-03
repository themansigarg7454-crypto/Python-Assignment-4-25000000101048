# Q48. Use the math module to calculate the value of a mathematical expression.

import math

# Expression: sqrt(a^2 + b^2) + log10(1000)
a = 3
b = 4

result = math.sqrt(math.pow(a, 2) + math.pow(b, 2)) + math.log10(1000)

print("Result:", result)
