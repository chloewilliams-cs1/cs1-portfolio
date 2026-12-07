#CramersRule.py


"""This program makes a 3 by 3 matrix"""


def det3(matrix):
    det = matrix[0][0] * ((matrix[1][1] * matrix[2][2]) - (matrix[1][2] * matrix[2][1])) - matrix[0][1] * ((matrix[1][0] * matrix[2][2]) - (matrix[1][2] * matrix[2][0])) + matrix[0][2] * ((matrix[1][0] * matrix[2][1]) - (matrix[1][1] * matrix[2][0]))
    return det



print("This program uses Cramer's Rule to solve a linear system.")
print("Enter each of 3 linear equations as four integers separated by a space.")
print("For example, x - 2y + 3z = 4 should be entered as 1 -2 3 4.")

equation = []
for i in range(1, 4):
    row = [int(num) for num in input(f"Enter equation {i}:").split()]
    equation.append(row)

A = [[equation[0][0], equation[0][1], equation[0][2]],
     [equation[1][0], equation[1][1], equation[1][2]],
     [equation[2][0], equation[2][1], equation[2][2]]]

Ax = [[equation[0][3], equation[0][1], equation[0][2]],
      [equation[1][3], equation[1][1], equation[1][2]],
      [equation[2][3], equation[2][1], equation[2][2]]]

Ay = [[equation[0][0], equation[0][3], equation[0][2]],
      [equation[1][0], equation[1][3], equation[1][2]],
      [equation[2][0], equation[2][3], equation[2][2]]]
 
Az = [[equation[0][0], equation[0][1], equation[0][3]],
      [equation[1][0], equation[1][1], equation[1][3]],
      [equation[2][0], equation[2][1], equation[2][3]]]


D = det3(A)
Dx = det3(Ax)
Dy = det3(Ay)
Dz = det3(Az)
    
print()
    
if D == 0:
    print("The system does not have a unique solution because the determinant is 0.")
else:
    x = Dx / D
    y = Dy / D
    z = Dz / D
    print(f"The system has a unique solution ({x:.2f}, {y:.2f}, {z:.2f}) ")
    
