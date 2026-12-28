class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        visited = set()
        self.adjList = [[] for _ in range(numCourses)]
        for course, req in prerequisites: 
            self.adjList[req].append(course)

        for i in range(numCourses):
            if i not in visited:
                path = set()
                isValid = self.dfs(i, visited, path)

                if not isValid:
                    return False
                
        
        return True
    
    def dfs(self, node: int, visited: set, path: set):

        visited.add(node)
        path.add(node)

        for nextNode in self.adjList[node]:
            if nextNode in path:
                return False
            
            if nextNode in visited:
                continue
            
            isValid = self.dfs(nextNode, visited, path)

            if not isValid:
                return False

        path.remove(node)
        return True

