from students import students

marks = list(students.values())

average = sum(marks) / len(marks)

highest = max(marks)
lowest = min(marks)

print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)


