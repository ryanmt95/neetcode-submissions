# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        if not root:
            return -1
        self.index = 0
        self.result = None
        self.k = k

        self.search(root)

        return self.result
    
    def search(self, root: TreeNode):

        if root.left and self.index < self.k:
            self.search(root.left)

        self.index += 1
        if self.index == self.k:
            self.result = root.val
        
        if root.right and self.index < self.k:
            self.search(root.right)