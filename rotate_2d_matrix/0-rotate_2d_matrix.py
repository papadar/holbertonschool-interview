#!/usr/bin/python3
"""2d matrix in place clockwise rotation"""


def rotate_2d_matrix(matrix):
    """loop through each row, and col replacing the value"""

    dim = len(matrix)
    neo = [row.copy() for row in matrix]

    # print(f"matrix size is {dim}")
    for row in range(len(matrix)):
        for col in range(len(matrix)):
            matrix[row][col] = neo[dim - 1 - col][row]
