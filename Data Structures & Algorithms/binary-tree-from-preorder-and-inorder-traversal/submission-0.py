# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None
        
        # Root can be find straight up with preorder
        root = TreeNode(preorder[0])
        # To find the middle we look for the index inorder of root value
        mid = inorder.index(preorder[0])
        # left goes up to mid but ommiting root value on preorder
        root.left = self.buildTree(preorder[1:mid + 1], inorder[:mid])
        # right starts from next element other than mid
        root.right = self.buildTree(preorder[mid + 1:], inorder[mid + 1:])

        return root