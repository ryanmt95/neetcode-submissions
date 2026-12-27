# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        if root is None:
            return "N"

        queue = deque([root])
        result = []

        while queue:
            node = queue.popleft()

            if node:
                result.append(str(node.val))

                queue.append(node.left)
                queue.append(node.right)
            
            else:
                result.append("N")
        
        return " ".join(result)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        nodes = deque(data.split(" "))

        rootValue = nodes.popleft()

        if rootValue == "N":
            return None
        
        root = TreeNode(int(rootValue))

        parentQueue = deque([root])

        while parentQueue:
            parent = parentQueue.popleft()

            childLeftVal = nodes.popleft()
            childRightVal = nodes.popleft()

            if childLeftVal != "N":
                childLeft = TreeNode(int(childLeftVal))
                parent.left = childLeft
                parentQueue.append(childLeft)
            
            childRight = None
            if childRightVal != "N":
                childRight = TreeNode(int(childRightVal))
                parent.right = childRight
                parentQueue.append(childRight)
           
        return root


