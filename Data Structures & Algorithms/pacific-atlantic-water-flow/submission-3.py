class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        cache = [[[None, None] for _ in range(len(heights[0]))] for _ in range(len(heights))]

        pacQueue = deque()
        atQueue = deque()

        for i in range(len(heights)):
            pacQueue.append((i, 0))
            atQueue.append((i, len(heights[0])-1))

        for j in range(len(heights[0])):
            pacQueue.append((0, j))
            atQueue.append((len(heights)-1, j))
        
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while pacQueue:
            i, j = pacQueue.popleft()
            cache[i][j][0] = True
            val = heights[i][j]

            for x, y in directions:
                newI, newJ = i+x, j+y
                
                if 0 <= newI < len(heights) and 0 <= newJ < len(heights[0]):
                    if cache[newI][newJ][0] is None and heights[newI][newJ] >= val:
                        pacQueue.append((newI, newJ))

        while atQueue:
            i, j = atQueue.popleft()
            cache[i][j][1] = True
            val = heights[i][j]

            for x, y in directions:
                newI, newJ = i+x, j+y
                
                if 0 <= newI < len(heights) and 0 <= newJ < len(heights[0]):
                    if cache[newI][newJ][1] is None and heights[newI][newJ] >= val:
                        atQueue.append((newI, newJ))

        for row in cache:
            print(row)

        result = []

        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if cache[i][j][0] and cache[i][j][1]:
                    result.append([i, j])
        return result