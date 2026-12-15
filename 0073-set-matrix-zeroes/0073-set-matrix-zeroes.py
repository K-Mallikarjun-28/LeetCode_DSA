class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        rows: int = len(matrix)

        if rows == 0:
            return

        cols: int = len(matrix[0])
        first_row_zero: bool = False
        first_col_zero: bool = False

        for col in range(cols):
            if matrix[0][col] == 0:
                first_row_zero = True

        for row in range(rows):
            if matrix[row][0] == 0:
                first_col_zero = True

        for row in range(1, rows):
            for col in range(1, cols):
                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0

        for row in range(1, rows):
            for col in range(1, cols):
                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        if first_row_zero:
            for col in range(cols):
                matrix[0][col] = 0

        if first_col_zero:
            for row in range(rows):
                matrix[row][0] = 0