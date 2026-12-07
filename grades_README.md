# Grade Calculator

A command-line program that computes each student's average and letter
grade, prints a one-line report per student, and ends with the class
topper and class average.

## Functions

| Function                 | What it does                                          |
|--------------------------|-------------------------------------------------------|
| `average(scores)`        | Returns the average of a list of scores (2 decimals). |
| `letter_grade(avg)`      | Returns the letter grade (A–F) for a numeric average. |
| `report(name, scores)`   | Returns a one-line summary string for one student.    |

**Design rule:** none of these functions print. They only compute and
return values. All printing happens in the main block.

## Grading scale

| Average | Grade |
|---------|-------|
| 90–100  | A     |
| 80–89   | B     |
| 70–79   | C     |
| 60–69   | D     |
| below 60| F     |

## Requirements

- Python 3 (any recent version)

## How to run

1. Open a terminal in the folder that contains `grades.py`.
2. Run:

   ```
   python grades.py
   ```

   (On some systems use `python3 grades.py`.)

The students are hard-coded inside the program, so no input is needed.

## Example output

```
Asha: avg 86.40, grade B
Ravi: avg 70.00, grade C
Meera: avg 57.00, grade F
Ann: avg 94.60, grade A
Dev: avg 82.80, grade B

Class topper: Ann (94.60)
Class average: 78.16
```

## Notes

- "Class average" is the average of each student's average.
- To test with different students, edit the `students` dictionary in the
  main block at the bottom of `grades.py`.
