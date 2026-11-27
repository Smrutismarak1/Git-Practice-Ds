def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 60:
        return "D"

    elif marks >= 40:
        return "E"

    else:
        return "FAIL"


students = {
    "Rahul": 85,
    "Amit": 72,
    "Priya": 90,
    "Sneha": 65,
    "Rohan": 80
}


for name, marks in students.items():

    grade = calculate_grade(marks)

    print(name, marks, grade)