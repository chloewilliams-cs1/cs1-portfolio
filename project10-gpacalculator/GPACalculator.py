#GPACalculator


"""This program writes a class Course with a constructor that accepts the course name, number of credits, and grade."""

class Course:
    def __init__(self, name, credit, grade):
        self.name = name
        self.credit = credit
        self.grade = grade
        
    @property
    def credit(self):
        return self._credit
    
    @credit.setter 
    def credit(self, credit):
        if credit <= 0:
            raise ValueError("Credits must be a positive integer.")
        self._credit = credit
    @property 
    def grade(self):
        return self._grade
    
    @grade.setter 
    def grade(self, grade):
        grade = grade.upper()
        if grade not in ["A", "B", "C", "D", "F"]:
            raise ValueError("Grade must be A, B, C, D, or F")
        self._grade = grade
        
    def __repr__(self):
        return(f"{self.name.upper()}, {self.grade}, {self.credit} credits")
    
    def getPoints(self):
        points = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
        return points[self.grade] * self.credit
    
def calculateGPA(courses):
    totalPoints = 0
    totalCredits = 0
    
    for course in courses:
        totalPoints += course.getPoints()
        totalCredits += course.credit
        
    return totalPoints / totalCredits

#MAIN PROGRAM

numCourses = int(input("How many courses did you take?\n"))

if numCourses <= 0:
    raise ValueError("Number of courses must be a positive integer")

courses = []

for i in range(numCourses):
    name = input(f"What is the name of course {i + 1}?\n")
    

    grade = input("What grade did you get?\n")
    

    if grade.upper() not in ["A", "B", "C", "D", "F"]:
        raise ValueError("Grade must be A, B, C, D, or F")
        
    credit = int(input(f"How many credits is course {i + 1}?\n"))
    
    course = Course(name, credit, grade)
    courses.append(course)
    
    print(course)
    
grades = [course.grade for course in courses]

gradeOrder = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}

grades.sort()

print("\nYour grades in order are:")

for grade in grades:
    print(grade)
    
    
gpa = calculateGPA(courses)
print(f"\nYour GPA is: {gpa:.3f}")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    