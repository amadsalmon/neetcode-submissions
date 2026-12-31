from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        number_of_islands = 0
        height, width = len(grid), len(grid[0])
        q = deque()

        for r in range(height):
            for c in range(width):
                if grid[r][c] == "1":
                    number_of_islands += 1
                    q.append((r, c))
                    
                    # Explore all connected pieces of land
                    while q:
                        r, c = q.popleft()

                        for dr, dc in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < height and 0 <= nc < width and grid[nr][nc] == "1":
                                q.append((nr, nc))
                                grid[nr][nc] = "0"

        return number_of_islands