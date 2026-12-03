class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        n = len(nums)
        total_sum = n * (n + 1) // 2
        inputsum = sum(nums)

        missing_element = total_sum - inputsum
        return missing_element