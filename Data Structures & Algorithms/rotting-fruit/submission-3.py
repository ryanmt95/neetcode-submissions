class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        queue = deque()
        freshFruit = set()
        visited = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i, j))
                    visited.add((i, j))
                elif grid[i][j] == 1:
                    freshFruit.add((i, j))
        
        queue.append('')
        timer = -1
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:
            node = queue.popleft()

            if node == '':
                timer += 1
                if queue:
                    queue.append('')
                
                continue
            
            if node in freshFruit:
                freshFruit.remove(node)
            
            for x, y in directions:
                i, j = x+node[0], y+node[1]

                if 0 <= i < len(grid) and 0 <= j < len(grid[0]):
                    if grid[i][j] == 1 and (i, j) not in visited:
                        queue.append((i, j))
                        visited.add((i, j))
        
        return -1 if len(freshFruit) > 0 else timer
            
            

