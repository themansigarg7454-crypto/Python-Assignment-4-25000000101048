# Q13. Write a function to calculate the area of a circle.

import math


def circle_area(radius):
    return math.pi * radius ** 2


print("Area of circle:", round(circle_area(7), 2))
