#!/usr/bin/python3
"""2d matrix in place clockwise rotation"""
import copy


def rotate_2d_matrix(matrix):
    """loop through each row, and col replacing the value"""

    dim = len(matrix)
    neo = copy.deepcopy(matrix)

    # print(f"matrix size is {dim}")
    for row in range(len(matrix)):
        for col in range(len(matrix)):
            matrix[row][col] = neo[dim - 1 - col][row]
