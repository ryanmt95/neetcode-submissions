class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        inf = 2147483647

        queue = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    queue.append(((i, j), 0))
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while queue:
            loc, distance = queue.popleft()
            i, j = loc

            grid[i][j] = distance 

            for x, y in directions: 
                newI, newJ = i+x, j+y

                if 0 <= newI < len(grid) and 0 <= newJ < len(grid[0]):
                    if grid[newI][newJ] == inf:
                        grid[newI][newJ] = distance + 1
                        queue.append(((newI, newJ), distance+1))
            
