# Q8. Calculate the GCD and LCM of two numbers using mathematical functions.

import math

a = 12
b = 18

gcd = math.gcd(a, b)
lcm = abs(a * b) // gcd

print("GCD:", gcd)
print("LCM:", lcm)
