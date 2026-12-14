class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle: list[list[int]] = []
        for row in range(numRows):
            current: list[int] = [1] * (row + 1)
            for col in range(1, row):
                current[col] = triangle[row - 1][col - 1] + triangle[row - 1][col]
            triangle.append(current)
        return triangle