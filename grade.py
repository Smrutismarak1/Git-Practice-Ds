def calculate_grade(marks):

    if marks >= 90:
        return "A"

    elif marks >= 80:
        return "B"

    elif marks >= 70:
        return "C"

    elif marks >= 40:
        return "D"

    return "FAIL"


print(calculate_grade(85))