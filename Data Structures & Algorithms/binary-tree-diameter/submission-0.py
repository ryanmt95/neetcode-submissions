# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.maxDiameter = 0

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        if not root: 
            return 0

        self.search(root)

        return self.maxDiameter
    
    def search(self, root: TreeNode) -> int:
        if not root.left and not root.right:
            print('single node')
            print(root.val)
            return 0

        left, right = 0, 0
        if root.left:        
            left = self.search(root.left) + 1
        
        if root.right:
            right = self.search(root.right) + 1

        self.maxDiameter = max(self.maxDiameter, left + right)

        return max(left, right)


