# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        self.k = k
        self.result = None

        self.search(root)
        
        return self.result
    
    def search(self, node: Optional[TreeNode]):

        if node is None:
            return 
        
        self.search(node.left)

        self.k -= 1
        if self.k == 0:
            self.result = node.val
        
        if self.result:
            return 
        
        self.search(node.right)