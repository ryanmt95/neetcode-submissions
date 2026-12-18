# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        self.maxValue = float('-inf')

        self.search(root)

        return self.maxValue

    
    def search(self, node):

        if node is None:
            return 0
        
        leftVal = max(0, self.search(node.left))
        rightVal = max(0, self.search(node.right))

        val = node.val + leftVal + rightVal

        self.maxValue = max(val, self.maxValue)

        return node.val + max(leftVal, rightVal)
