from functools import cache

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @cache
        def helper(i: int, last_taken: int) -> int:
            if i == len(nums): return 0
            
            skip = helper(i + 1, last_taken)  # skip current number
            take = 1 + helper(i + 1, nums[i]) if last_taken < nums[i] else 0  # take current number

            return max(skip, take)

        return helper(0, float("-inf"))

