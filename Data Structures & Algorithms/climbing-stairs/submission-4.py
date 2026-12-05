class Solution:
    def climbStairs(self, n: int) -> int:
        
        memo = [-1] * (n+1)
        memo[0] = 1
        memo[1] = 1

        def ways(i):
            if memo[i] != -1:
                return memo[i]
            memo[i] = ways(i - 1) + ways(i - 2)
            return memo[i]

        return ways(n)