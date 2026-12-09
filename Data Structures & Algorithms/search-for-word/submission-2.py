class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        self.board = board
        self.word = word
        for i, row in enumerate(board):
            for j, cell in enumerate(row):
                if cell == word[0] and self.search(0, i, j, set()):
                    return True

        return False                   
    
    def search(self, index, i, j, visited):

        if self.word[index] != self.board[i][j]:
            return False
        
        visited.add((i, j))

        if len(visited) == len(self.word):
            return True
            
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for x, y in directions:
            newI, newJ = i+x, j+y

            if 0 <= newI < len(self.board) and 0 <= newJ < len(self.board[0]) and (newI, newJ) not in visited:
                if self.search(index+1, newI, newJ, visited):
                    return True
        
        visited.remove((i, j))
        return False