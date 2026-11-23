from students import students

marks = list(students.values())

average = sum(marks) / len(marks)

print("Average marks:", average)