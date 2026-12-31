class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        self.board = board
        visited = set()

        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i, j) not in visited and board[i][j] == "O":
                    island = set()
                    isEdge = self.search((i, j), visited, island)

                    if not isEdge:
                        for r, c in island:
                            board[r][c] = "X"
    
    def search(self, loc: tuple[int, int], visited: set, island: set) -> bool:

        queue = deque([loc])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        i, j = loc
        isEdge = i == 0 or j == 0 or i == len(self.board)-1 or j == len(self.board[0])-1

        while queue:
            i, j = queue.pop()

            visited.add((i, j))
            island.add((i, j))

            for x, y in directions:
                newI, newJ = x+i, y+j

                if 0 <= newI < len(self.board) and 0 <= newJ < len(self.board[0]):
                    if (newI, newJ) not in visited and self.board[newI][newJ] == 'O':
                        isNEdge = self.search((newI, newJ), visited, island)
                        isEdge = isNEdge or isEdge
        
        return isEdge
