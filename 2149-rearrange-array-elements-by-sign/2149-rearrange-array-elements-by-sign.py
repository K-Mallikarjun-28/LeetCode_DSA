class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        result: list[int] = [0] * len(nums)
        pos_idx: int = 0
        neg_idx: int = 1

        for value in nums:
            if value > 0:
                result[pos_idx] = value
                pos_idx += 2
            else:
                result[neg_idx] = value
                neg_idx += 2

        return result