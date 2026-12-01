# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        self.ancestor = None
        self.search(root, p, q)

        return self.ancestor 
        
    def search(self, root, p, q):  
        if not root:
            return 0

        isAncestor = 0
        left, right = self.search(root.left, p, q), self.search(root.right, p, q)

        if root.val == p.val or root.val == q.val:
            isAncestor += 1
        
        isAncestor = isAncestor + left + right

        if isAncestor == 2:
            self.ancestor = root
        
        return 1 if isAncestor > 0 else 0