# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []
        
        result = []
        q = deque()
        q.append((root, 0))

        while q:
            popped_node, popped_level = q.popleft()

            if popped_level + 1 > len(result): result.append([])
            result[popped_level].append(popped_node.val)

            if popped_node.left: 
                q.append((popped_node.left, popped_level + 1))
            if popped_node.right: 
                q.append((popped_node.right, popped_level + 1))

        return result 
