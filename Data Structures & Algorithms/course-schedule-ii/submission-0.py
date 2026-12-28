class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        self.adjList = [[] for _ in range(numCourses)]
        self.invalid = False
        visited = set()
        path = set()

        for a, b in prerequisites: 
            self.adjList[b].append(a)
        
        self.result = deque()

        for i in range(numCourses):
            if i not in visited: 
                self.search(i, visited, path)
        
        print(self.invalid)
        return list(self.result) if not self.invalid else []

    def search(self, course: int, visited: set, path: set) -> None: 

        visited.add(course)
        path.add(course)

        for n in self.adjList[course]:
            if n in path: 
                self.invalid = True

            if n in visited:
                continue
            self.search(n, visited, path)
        
        path.remove(course)
        self.result.appendleft(course)
         