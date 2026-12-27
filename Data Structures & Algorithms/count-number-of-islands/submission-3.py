class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        totalVisited = set()
        islands = 0
        self.grid = grid

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in totalVisited and grid[i][j] == "1":
                    islands += 1
                    visited = set()

                    self.search((i, j), visited)
                    totalVisited = totalVisited.union(visited)

        return islands

    def search(self, loc: tuple(int, int), visited: set):
        
        visited.add(loc)
        i, j = loc
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for x, y in directions:
            newI, newJ = i+x, j+y

            if 0 <= newI < len(self.grid) and 0 <= newJ < len(self.grid[0]):
                if (newI, newJ) not in visited and self.grid[i][j] == "1":
                    self.search((newI, newJ), visited)
        
        return