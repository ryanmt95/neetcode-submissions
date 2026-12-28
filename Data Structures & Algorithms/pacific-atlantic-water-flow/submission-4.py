class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        cache = [[[None, None] for _ in range(len(heights[0]))] for _ in range(len(heights))]


        pacQueue = deque()
        pacVisited = set()
        atQueue = deque()
        atVisited = set()

        for i in range(len(heights)):
            pacVisited.add((i, 0))
            pacQueue.append((i, 0))
            atVisited.add((i, len(heights[0])-1))
            atQueue.append((i, len(heights[0])-1))

        for j in range(len(heights[0])):
            pacVisited.add((0, j))
            pacQueue.append((0, j))
            atVisited.add((len(heights)-1, j))
            atQueue.append((len(heights)-1, j))
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while pacQueue:
            i, j = pacQueue.popleft()
            cache[i][j][0] = True
            val = heights[i][j]

            for x, y in directions:
                newI, newJ = i+x, j+y
                
                if 0 <= newI < len(heights) and 0 <= newJ < len(heights[0]):
                    if (newI, newJ) not in pacVisited and cache[newI][newJ][0] is None and heights[newI][newJ] >= val:
                        pacVisited.add((newI, newJ))
                        pacQueue.append((newI, newJ))

        while atQueue:
            i, j = atQueue.popleft()
            cache[i][j][1] = True
            val = heights[i][j]

            for x, y in directions:
                newI, newJ = i+x, j+y
                
                if 0 <= newI < len(heights) and 0 <= newJ < len(heights[0]):
                    if (newI, newJ) not in atVisited and cache[newI][newJ][1] is None and heights[newI][newJ] >= val:
                        atVisited.add((newI, newJ))
                        atQueue.append((newI, newJ))

        result = []

        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if cache[i][j][0] and cache[i][j][1]:
                    result.append([i, j])
        return result