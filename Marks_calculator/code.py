# Student Marks Calculator
marks = []
number_of_subjects = int(input("Enter number of subjects: "))

for i in range(number_of_subjects):
    mark = float(input(f"Enter mark for subject {i + 1}: "))
    marks.append(mark)

total = sum(marks)
average = total / number_of_subjects if number_of_subjects > 0 else 0

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Needs improvement"

print("\\n--- Result ---")
print("Total:", total)
print("Average:", round(average, 2))
print("Grade:", grade)
