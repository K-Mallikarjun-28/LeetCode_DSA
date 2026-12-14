class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        positives: list[int] = []
        negatives: list[int] = []

        for value in nums:
            if value > 0:
                positives.append(value)
            else:
                negatives.append(value)

        result: list[int] = [0] * n

        for i in range(n // 2):
            result[2 * i] = positives[i]
            result[2 * i + 1] = negatives[i]

        return result