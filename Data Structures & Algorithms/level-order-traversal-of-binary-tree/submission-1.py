# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        result = []

        nodes = []
        if root:
            nodes.append(root)

        while nodes:
            nodeLevel = []
            valuesLevel = []
            for node in nodes:
                valuesLevel.append(node.val)
                if node.left:
                    nodeLevel.append(node.left)
                if node.right:
                    nodeLevel.append(node.right)
            
            result.append(valuesLevel)
            nodes = nodeLevel
        
        return result