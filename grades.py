"""
Grade calculator.

Computes each student's average and letter grade, prints a one-line
report per student, and finishes with the class topper and class average.

Design rule: the helper functions never print. They only compute and
return values. All printing happens in the main block at the bottom.
"""


def average(scores):
    """Return the average of a list of scores, rounded to 2 decimals.

    Returns 0.0 if the list is empty, so the caller never divides by zero.
    """
    if not scores:                 # empty list is falsy
        return 0.0
    return round(sum(scores) / len(scores), 2)


def letter_grade(avg):
    """Return the letter grade (A-F) for a numeric average."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def report(name, scores):
    """Return a one-line summary string for one student.

    Example: "Asha: avg 86.33, grade B"
    """
    avg = average(scores)
    grade = letter_grade(avg)
    return f"{name}: avg {avg:.2f}, grade {grade}"


if __name__ == "__main__":
    # Hard-coded students: name -> list of scores.
    students = {
        "Asha": [92, 85, 88, 90, 77],
        "Ravi": [70, 65, 80, 60, 75],
        "Meera": [55, 60, 48, 70, 52],
        "Ann": [95, 98, 91, 89, 100],
        "Dev": [82, 79, 85, 88, 80],
    }

    # Print one report line per student.
    for name, scores in students.items():
        print(report(name, scores))

    # Work out the class topper and the class average.
    topper = None            # best-so-far pattern
    topper_avg = None
    class_totals = []        # collect each student's average

    for name, scores in students.items():
        avg = average(scores)
        class_totals.append(avg)
        if topper_avg is None or avg > topper_avg:
            topper_avg = avg
            topper = name

    class_average = average(class_totals)

    print(f"\nClass topper: {topper} ({topper_avg:.2f})")
    print(f"Class average: {class_average:.2f}")
