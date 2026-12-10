# GPA Calculator

## Description
This program calculates a student's Grade Point Average (GPA) based on the courses they have taken, the number of credits for each course, and the grades they received. It uses a Course class to store course information and calculate grade points.

## Features
- Allows the user to enter multiple courses.
- Stores the course name, credit hours, and letter grade.
- Converts letter grades into grade points:
  - A = 4.0
  - B = 3.0
  - C = 2.0
  - D = 1.0
  - F = 0.0
- Checks that credits are positive and grades are valid.
- Displays the courses and grades entered.
- Sorts and displays grades alphabetically.
- Calculates and displays the final GPA to three decimal places.

## How to Run
1. Open the program in a Python IDE.
2. Run `GPACalculator.py`.
3. Enter the number of courses you took.
4. Enter each course's name, letter grade, and number of credits.
5. The program will display your grades and calculated GPA.

## How GPA Is Calculated
The program multiplies each course's grade points by its credit hours. It then adds the total grade points and divides by the total number of credits.

**Formula:**

GPA = Total Grade Points / Total Credit Hours

## Requirements
- Python 3
- No additional libraries are required.

## Author
Created as a Computer Science 1 programming project.
