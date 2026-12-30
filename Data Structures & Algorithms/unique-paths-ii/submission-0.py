
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        m, n = len(obstacleGrid), len(obstacleGrid[0])

        def is_in_bounds(r: int, c: int) -> bool:
            return 0 <= r < m and 0 <= c < n

        memo = {}

        def helper(r: int, c: int) -> int:
            if not is_in_bounds(r, c) or obstacleGrid[r][c] == 1: 
                return 0
            if (r, c) == (m - 1, n - 1):
                memo[(r, c)] = 1
                return 1
            if (r, c) in memo: return memo[(r, c)]

            memo[(r, c)] = helper(r + 1, c) + helper(r, c + 1)

            return memo[(r, c)]
        
        return helper(0, 0)