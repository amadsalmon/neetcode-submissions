class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        memo = [[-1 for _ in range(n)] for _ in range(m)]

        def dp(i1: int, i2: int) -> int:
            if i1 >= m or i2 >= n:
                return 0
            if memo[i1][i2] != -1:
                return memo[i1][i2]
            
            if text1[i1] == text2[i2]:
                memo[i1][i2] = 1 + dp(i1 + 1, i2 + 1)
            else:       
                memo[i1][i2] =  max(
                    dp(i1 + 1, i2),
                    dp(i1, i2 + 1)
                )

            return memo[i1][i2]

        return dp(0, 0)