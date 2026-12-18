"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        self.cloneMap = dict()

        if node:
            self.search(node, set())
            self.cloneNeighbours(node, set())
            return self.cloneMap[node]
        
        else:
            return None

    def search(self, node, visited):

        visited.add(node)
        cloneNode = Node(node.val)
        self.cloneMap[node] = cloneNode

        for n in node.neighbors:
            if n not in visited:
                self.search(n, visited)
        
        return
    
    def cloneNeighbours(self, node, visited):

        visited.add(node)
        
        for n in node.neighbors:
            clone = self.cloneMap[node]
            neighbourClone = self.cloneMap[n]
            clone.neighbors.append(neighbourClone)

            if n not in visited:
                self.cloneNeighbours(n, visited)
        
        return