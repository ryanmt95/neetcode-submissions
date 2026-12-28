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
        
    def search(self, root, maxVal, minVal) -> bool:

        if root.val >= maxVal or root.val <= minVal:
            return False
        
        isLeftValid = True
        if root.left:
            isLeftValid = self.search(root.left, root.val, minVal)
        
        isRightValid = True
        if root.right:
            isRightValid = self.search(root.right, maxVal, root.val)
        
        return isLeftValid and isRightValid