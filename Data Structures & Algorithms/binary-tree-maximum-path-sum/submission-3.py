# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        if root is None:
            return 0
        
        self.maxValue = float('-inf')
        self.search(root)

        return self.maxValue
    
    def search(self, node: TreeNode):

        if node.left is None and node.right is None: 
            self.maxValue = max(self.maxValue, node.val)
            return node.val
        
        leftVal = 0
        rightVal = 0

        if node.left: 
            leftVal = max(leftVal, self.search(node.left))
        
        if node.right: 
            rightVal = max(rightVal, self.search(node.right))
        
        total = node.val + leftVal + rightVal 
        self.maxValue = max(self.maxValue, total)

        return max(node.val + leftVal, node.val + rightVal)
        

