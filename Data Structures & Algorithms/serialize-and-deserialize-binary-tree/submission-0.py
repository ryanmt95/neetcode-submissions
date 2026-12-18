# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        if not root:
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
        
        return ",".join(result)


        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:

        queue = deque(data.split(","))

        rootVal = queue.popleft()
        if rootVal == 'N':
            return None
        root = TreeNode(int(rootVal))

        treeQueue = deque([root])

        while queue:
            leftVal = queue.popleft()
            rightVal = queue.popleft()

            node = treeQueue.popleft()
            if leftVal != 'N':
                node.left = TreeNode(int(leftVal))
                treeQueue.append(node.left)

            if rightVal != 'N':
                node.right = TreeNode(int(rightVal))
                treeQueue.append(node.right)

        return root
