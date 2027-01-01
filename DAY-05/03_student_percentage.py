english = float(input("Enter English marks: "))
maths = float(input("Enter Mathematics marks: "))
physics = float(input("Enter Physics marks: "))
chemistry = float(input("Enter Chemistry marks: "))
computer = float(input("Enter Computer Science marks: "))

total_marks = english + maths + physics + chemistry + computer

maximum_marks = 500

percentage = (total_marks / maximum_marks) * 100

print("\nTotal Marks:", total_marks)
print(f"Percentage: {percentage:.2f}%")
