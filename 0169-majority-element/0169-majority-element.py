class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = 0
        count = 0

        for value in nums:
            if count == 0:
                candidate = value
                count = 1
            elif value == candidate:
                count += 1
            else:
                count -= 1

        return candidate