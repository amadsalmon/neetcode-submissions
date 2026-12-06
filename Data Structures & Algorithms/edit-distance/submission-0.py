class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n1, n2 = len(word1), len(word2)

        if n1 < n2: return self.minDistance(word2, word1)  # ensure word1 is longer
        
        memo = [[-1] * n1 for _ in range(n2)]

        def minDis(i1: int, i2: int) -> int:
            if i1 == n1 and i2 == n2:
                return 0
            elif i1 < n1 and i2 == n2:
                return n1 - i1
            elif i1 == n1 and i2 < n2:
                return n2 - i2
            
            if memo[i2][i1] != -1:
                return memo[i2][i1]

            if word1[i1] == word2[i2]:
                memo[i2][i1] = minDis(i1 + 1, i2 + 1)
            else:
                memo[i2][i1] = 1 + min(
                    minDis(i1 + 1   ,      i2   ),  # delete
                    minDis(i1       , i2 + 1    ),  # replace
                    minDis(i1 + 1   , i2 + 1    )   # replace
                )
            
            return memo[i2][i1]

        return minDis(0, 0)
