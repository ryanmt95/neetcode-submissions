# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if not root:
            return True
        
        return self.search(root, float('inf'), float('-inf'))
    
    def search(self, node, maxVal, minVal):

        if node.val >= maxVal or node.val <= minVal:
            return False
        
        if node.left and not self.search(node.left, node.val, minVal):
            return False
        if node.right and not self.search(node.right, maxVal, node.val):
            return False

        return True
