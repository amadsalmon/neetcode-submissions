class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        HEIGHT, WIDTH = len(grid), len(grid[0])
        memo = [[float("inf")] * WIDTH for h in range(HEIGHT)]

        # Initialize memo with running sum of top row and most-left col
        memo[0][0] = grid[0][0]
        for col in range(1, WIDTH):
            memo[0][col] = memo[0][col - 1] + grid[0][col]
        for row in range(1, HEIGHT):
            memo[row][0] = memo[row - 1][0] + grid[row][0]

        def minPathSumAtPos(row: int, col: int) -> int:
            if row < 0 or col < 0: 
                return
            if memo[row][col] != float("inf"):
                return memo[row][col]

            memo[row][col] = grid[row][col] + min(
                minPathSumAtPos(row - 1, col),  # moving up
                minPathSumAtPos(row, col - 1)   # moving left
            )
            return memo[row][col]

        return minPathSumAtPos(HEIGHT - 1, WIDTH - 1)
