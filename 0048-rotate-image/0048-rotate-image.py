class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n: int = len(matrix)

        for row in range(n):
            for col in range(row + 1, n):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

        for row in range(n):
            matrix[row].reverse()


def print_row(row: list[int]) -> None:
    print(row)


def print_matrix(matrix: list[list[int]]) -> None:
    for row in matrix:
        print_row(row)


def main() -> None:
    matrix: list[list[int]] = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
        [13, 14, 15, 16],
    ]

    sol: Solution = Solution()

    sol.rotate(matrix)
    print_matrix(matrix)


if __name__ == "__main__":
    main()