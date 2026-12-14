# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        return self.search(root, float('inf'), float('-inf'))
    
    def search(self, node: Optional[TreeNode], maxVal, minVal):

        if node is None:
            return True
        
        if node.val >= maxVal or node.val <= minVal:
            return False
        
        return self.search(node.left, min(maxVal, node.val), minVal) and self.search(node.right, maxVal, max(minVal, node.val))
        