# Function that returns a grade from marks out of 100
def grade(a):
    if  a >= 90:
         return "Grade A"
    elif a >= 75:
         return "Grade B"
    elif a >= 50:
         return "Grade C"
    else:
         return "Fail"

print(grade(100))
print(grade(75))
print(grade(50))
print(grade(49))