class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        self.visited = set()
        count = 0

        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                if cell == "1" and (i, j) not in self.visited:
                    self.search(grid, i, j)
                    count += 1
        
        return count

    def search(self, grid, i, j):
        if (i, j) in self.visited:
            return

        self.visited.add((i, j))
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for x, y in directions:
            newI, newJ = i+x, j+y

            if 0 <= newI < len(grid) and 0 <= newJ < len(grid[0]):
                if grid[newI][newJ] == "1":
                    self.search(grid, newI, newJ)
        
        return