# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root, local_max, local_min):
            if root is None:
                return True
            if not (local_min < root.val < local_max):
                return False
            
            return dfs(root.left, root.val, local_min) and dfs(root.right, local_max, root.val)
        return dfs(root, float("inf"), -float("inf"))