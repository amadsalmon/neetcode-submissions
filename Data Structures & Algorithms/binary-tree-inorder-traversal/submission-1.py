# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        # return self.inorderTraversal_recursive(root)
        return self.inorderTraversal_iterative(root)
    
    def inorderTraversal_recursive(self, root: Optional[TreeNode]) -> List[int]:
        tree = []

        def traverse(node: Optional[TreeNode]) -> None:
            if not node: return
            traverse(node.left)
            tree.append(node.val)
            traverse(node.right)

        traverse(root)
        return tree

    def inorderTraversal_iterative(self, root: Optional[TreeNode]) -> List[int]:
        tree = []
        stack = []
        current = root

        while current or stack:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            tree.append(current.val)
            current = current.right

        return tree
