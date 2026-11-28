from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ALL_DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        HEIGHT, WIDTH = len(heights), len(heights[0])

        def areCoordinatesInBounds(r: int, c: int) -> bool:
            return 0 <= r < HEIGHT and 0 <= c < WIDTH

        def isPacificOcean(r: int, c: int) -> bool:
            return (r < HEIGHT and c < 0) or (r < 0 and c < WIDTH)
        
        def isAtlanticOcean(r: int, c: int) -> bool:
            return c >= WIDTH or r >= HEIGHT

        def getPacificEdgeTiles() -> List[List[int]]:
            res = []
            for c in range(WIDTH):
                res.append((0, c))
            for r in range(1, HEIGHT):
                res.append((r,0))
            return res

        def getAtlanticEdgeTiles() -> List[List[int]]:
            res = []
            for c in range(WIDTH):
                res.append((HEIGHT - 1, c))
            for r in range(0, HEIGHT - 1):
                res.append((r, WIDTH - 1))
            return res

        pacificEdgeTiles = getPacificEdgeTiles()
        atlanticEdgeTiles = getAtlanticEdgeTiles()

        tilesConnectedToPacific = set(pacificEdgeTiles)
        pacific_q = deque(pacificEdgeTiles)

        while pacific_q:
            r, c = pacific_q.pop()
     
            tilesConnectedToPacific.add((r, c))

            for dr, dc in ALL_DIRECTIONS:
                if areCoordinatesInBounds(r + dr, c + dc) and (r + dr, c + dc) not in tilesConnectedToPacific:
                    if heights[r + dr][c + dc] >= heights[r][c]:
                        pacific_q.append((r + dr, c + dc))

        tilesConnectedToAtlantic = set(atlanticEdgeTiles) 
        atlantic_q = deque(atlanticEdgeTiles)

        while atlantic_q:
            r, c = atlantic_q.pop()
     
            tilesConnectedToAtlantic.add((r, c))

            for dr, dc in ALL_DIRECTIONS:
                if areCoordinatesInBounds(r + dr, c + dc) and (r + dr, c + dc) not in tilesConnectedToAtlantic:
                    if heights[r + dr][c + dc] >= heights[r][c]:
                        atlantic_q.append((r + dr, c + dc))

        result_set = tilesConnectedToPacific.intersection(tilesConnectedToAtlantic)

        return [[r,c] for r,c in result_set]









