class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)

        if n < 2:
            return []

        value_to_index = {}

        for current in range(n):
            complement = target - nums[current]

            if complement in value_to_index:
                return [
                    value_to_index[complement],
                    current,
                ]

            value_to_index[nums[current]] = current

        return []


if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9

    solution = Solution()
    answer = solution.twoSum(nums, target)

    print(*answer)