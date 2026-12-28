class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        self.adjList = [[] for _ in range(n)]

        for a, b in edges:
            self.adjList[a].append(b)
            self.adjList[b].append(a)

        visited = set()
        islands = 0
        
        for i in range(n):
            if i not in visited:
                islands += 1
                self.search(i, visited)

        return islands
    
    def search(self, node: int, visited: set) -> None:
        
        visited.add(node)

        for n in self.adjList[node]:
            if n in visited:
                continue
            
            self.search(n, visited)