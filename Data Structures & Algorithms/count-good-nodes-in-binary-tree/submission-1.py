# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        return self.search(root, float('-inf'))
    
    def search(self, node, maxVal):

        if node is None:
            return 0
        
        isGoodNode = 1 if node.val >= maxVal else 0

        maxVal = max(maxVal, node.val)
        leftNodes = self.search(node.left, maxVal)
        rightNodes = self.search(node.right, maxVal)

        return leftNodes + rightNodes + isGoodNode