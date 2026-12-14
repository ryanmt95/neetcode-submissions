# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        self.arr = []
        if root:
            self.search(root)

        return self.arr[k-1]

    def search(self, node):

        if node.left is None and node.right is None:
            self.arr.append(node.val)
            return

        if node.left:
            self.search(node.left)
        
        self.arr.append(node.val)

        if node.right:
            self.search(node.right)