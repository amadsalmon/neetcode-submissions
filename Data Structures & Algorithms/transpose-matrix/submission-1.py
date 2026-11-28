class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        """Two solutions exactly equivalent one to the other. Simple style variation"""
        
        # return self.transpose_expanded(matrix)
        return self.transpose_oneline(matrix)
    
    def transpose_oneline(self, matrix: List[List[int]]) -> List[List[int]]:
        return [[matrix[r][c] for r in range(len(matrix))] for c in range(len(matrix[0]))]
    
    def transpose_expanded(self, matrix: List[List[int]]) -> List[List[int]]:
        HEIGHT = len(matrix)
        WIDTH = len(matrix[0])

        transposed_matrix = [[0 for _ in range(HEIGHT)] for _ in range(WIDTH)]

        for r in range(HEIGHT):
            for c in range(WIDTH):
                transposed_matrix[c][r] = matrix[r][c]
        
        return transposed_matrix