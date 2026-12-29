from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        HEIGHT, WIDTH = len(grid), len(grid[0])
        ALL_DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        FRESH, ROTTEN = 1, 2

        def is_in_bounds(r, c):
            return 0 <= r < HEIGHT and 0 <= c < WIDTH

        q = deque()
        fresh_count = 0
        clock = 0

        # Initial pass to collect information
        for row in range(HEIGHT):
            for col in range(WIDTH):
                if grid[row][col] == FRESH:
                    fresh_count += 1
                elif grid[row][col] == ROTTEN:
                    q.append((row, col, 0))
        
        if fresh_count == 0: return 0

        while q:
            row, col, rotting_time = q.popleft()
            clock = max(clock, rotting_time)
            
            # Explore all neighbours
            for dr, dc in ALL_DIRECTIONS:
                nr, nc = row + dr, col + dc
                if is_in_bounds(nr, nc) and grid[nr][nc] == FRESH:
                    grid[nr][nc] = ROTTEN
                    fresh_count -= 1
                    q.append((nr, nc, rotting_time + 1))
            
        return clock if fresh_count == 0 else -1
