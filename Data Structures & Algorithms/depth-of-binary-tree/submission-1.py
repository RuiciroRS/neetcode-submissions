# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def countNodes(root):
            if root is None:
                return 0
            return 1 + max(countNodes(root.left), countNodes(root.right))
        return countNodes(root)