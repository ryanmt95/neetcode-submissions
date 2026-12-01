# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        self.search(root, float('-inf'))

        return self.count

    def search(self, node, maxVal):

        if not node:
            return 
        
        if node.val >= maxVal:
            self.count += 1
        
        self.search(node.left, max(maxVal, node.val))
        self.search(node.right, max(maxVal, node.val))
        