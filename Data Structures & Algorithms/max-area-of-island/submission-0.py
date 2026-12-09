class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        totalVisited = set()
        self.grid = grid
        maxArea = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1 and (i, j) not in totalVisited:
                    visited = self.searchArea(i, j, set())
                    maxArea = max(maxArea, len(visited))
                    totalVisited.update(visited)
        
        return maxArea

    def searchArea(self, i, j, visited):

        visited.add((i, j))

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for x, y in directions:
            newI, newJ = x+i, y+j

            if 0 <= newI < len(self.grid) and 0 <= newJ < len(self.grid[0]):
                if self.grid[newI][newJ] == 1 and (newI, newJ) not in visited:
                    self.searchArea(newI, newJ, visited)

        return visited