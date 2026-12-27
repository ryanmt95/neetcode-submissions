class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        maxArea = 0
        self.grid = grid
        visited = set()
        self.directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if (i, j) not in visited and grid[i][j] == 1:
                    area = self.search((i, j), visited)
                    maxArea = max(area, maxArea)
        
        return maxArea
    
    def search(self, loc: tuple[int, int], visited: set) -> int:

        i, j = loc
        visited.add((i, j))
        area = 1

        for x, y in self.directions:
            newI, newJ = i+x, j+y

            if 0 <= newI < len(self.grid) and 0 <= newJ < len(self.grid[0]):
                if (newI, newJ) not in visited and self.grid[newI][newJ] == 1:
                    area += self.search((newI, newJ), visited)
        
        return area