"""
Problem: Set Matrix Zeroes

Given an m x n integer matrix, if an element is 0, set its entire row and
column to 0's. You must do it in place.

Examples:
    Input: matrix = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    Output: [[1, 0, 1], [0, 0, 0], [1, 0, 1]]

    Input: matrix = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    Output: [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
"""


# Brute Force Approach
# class Solution:
#     def setZeroes(self, matrix: list[list[int]]) -> None:
#         if not matrix or not matrix[0]:
#             return
#
#         rows, cols = len(matrix), len(matrix[0])
#
#         for i in range(rows):
#             for j in range(cols):
#                 if matrix[i][j] == 0:
#                     for col in range(cols):
#                         if matrix[i][col] != 0:
#                             matrix[i][col] = None
#                     for row in range(rows):
#                         if matrix[row][j] != 0:
#                             matrix[row][j] = None
#
#         for i in range(rows):
#             for j in range(cols):
#                 if matrix[i][j] is None:
#                     matrix[i][j] = 0


# Better Approach
# class Solution:
#     def setZeroes(self, matrix: list[list[int]]) -> None:
#         if not matrix or not matrix[0]:
#             return
#
#         rows, cols = len(matrix), len(matrix[0])
#         row = [0] * rows
#         col = [0] * cols
#
#         for i in range(rows):
#             for j in range(cols):
#                 if matrix[i][j] == 0:
#                     row[i] = 1
#                     col[j] = 1
#
#         for i in range(rows):
#             for j in range(cols):
#                 if row[i] == 1 or col[j] == 1:
#                     matrix[i][j] = 0


# Optimal Approach
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        if not matrix or not matrix[0]:
            return

        rows, cols = len(matrix), len(matrix[0])
        col_0 = 1

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    if j != 0:
                        matrix[0][j] = 0
                    else:
                        col_0 = 0

        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][j] != 0 and (matrix[0][j] == 0 or matrix[i][0] == 0):
                    matrix[i][j] = 0

        if matrix[0][0] == 0:
            for j in range(cols):
                matrix[0][j] = 0

        if col_0 == 0:
            for i in range(rows):
                matrix[i][0] = 0
