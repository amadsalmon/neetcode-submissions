from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        HEIGHT = len(grid)
        WIDTH = len(grid[0])
        ALL_DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        q = deque()
        healthy = 0
        max_time = 0

        # Initial pass to collect information
        for row in range(HEIGHT):
            for col in range(WIDTH):
                if grid[row][col] == 1:
                    healthy += 1
                elif grid[row][col] == 2:
                    q.append((row, col, 0))
        
        while q:
            row, col, rotting_time = q.popleft()
            max_time = max(max_time, rotting_time)
            
            # Explore all neighbours
            for dr, dc in ALL_DIRECTIONS:
                if (
                    row + dr in range(HEIGHT) and 
                    col + dc in range(WIDTH) and 
                    grid[row + dr][col + dc] == 1
                ):
                    grid[row + dr][col + dc] = 2
                    healthy -= 1
                    q.append((row + dr, col + dc, rotting_time + 1))
            
        return max_time if healthy == 0 else -1
