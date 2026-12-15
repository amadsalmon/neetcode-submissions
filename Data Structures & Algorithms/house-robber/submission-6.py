class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def robber(i: int) -> int:
            if i >= len(nums): return 0
            if i in memo: return memo[i]

            memo[i] = max(
                robber(i + 1), 
                nums[i] + robber(i + 2)
            )

            return memo[i]
        
        return robber(0)