# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not root and not subRoot:
            return True
        if not root and subRoot:
            return False
        
        if root and subRoot and root.val == subRoot.val:
            isTree = self.isSameTree(root, subRoot)

            if isTree:
                return True
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
    
    def isSameTree(self, nodeA, nodeB):

        if not nodeA and not nodeB:
            return True
        
        if nodeA and nodeB and nodeA.val == nodeB.val:
            return self.isSameTree(nodeA.left, nodeB.left) and self.isSameTree(nodeA.right, nodeB.right)
        
        return False
        