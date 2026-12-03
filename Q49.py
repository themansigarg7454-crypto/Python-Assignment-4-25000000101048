# Q49. Use a user-defined module for student marks calculation.

import student_marks

marks = [78, 85, 69, 91, 74]

print("Total     :", student_marks.total(marks))
print("Percentage:", student_marks.percentage(marks))
print("Grade     :", student_marks.grade(marks))
