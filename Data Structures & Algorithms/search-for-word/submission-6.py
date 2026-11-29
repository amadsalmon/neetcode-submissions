class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        height = len(board)
        width = len(board[0])
        all_directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        def findStartingLettersCoordinates() -> tuple[int, int]:
            res = []
            for row in range(height):
                for col in range(width):
                    if board[row][col] == word[0]:
                        res.append((row, col))
            return res
    
        visited = set()    
        def dfs(row: int, col: int, expected_letter_index: int) -> bool:
            if expected_letter_index >= len(word):
                return True
            if ((row, col) in visited) or (row not in range(height)) or (col not in range(width)):
                return False
            
            visited.add((row, col))
            if word[expected_letter_index] == board[row][col]:
                for dr, dc in all_directions:
                    if dfs(row + dr, col + dc, expected_letter_index + 1):
                        return True
            visited.remove((row, col))
            
            return False
                
        starting_letters = findStartingLettersCoordinates()
        for start_row, start_col in starting_letters:
            visited = set()
            if dfs(start_row, start_col, 0):
                return True
        
        return False

