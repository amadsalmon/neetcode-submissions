# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        new_node = TreeNode(val)
        if not root: return new_node
        
        current = root
        while current:
            if current.val > val:
                if current.left is not None:
                    current = current.left
                else:
                    current.left = new_node
                    return root
            else:
                if current.right is not None:
                    current = current.right
                else:
                    current.right = new_node
                    return root
        
        return root