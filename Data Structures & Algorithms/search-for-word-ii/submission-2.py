class Trie:
    def __init__(self):

        self.root = dict()
    
    def addWord(self, word):

        node = self.root

        for c in word:
            if c not in node:
                node[c] = dict()
            
            node = node[c]
        
        node['_'] = word
    
    def getNode(self, char, node):

        if char not in node:
            return None
        
        else:
            nextNode = node[char]

            if '_' in nextNode:
                return (True, nextNode)
            
            else:
                return (False, nextNode)

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        self.trie = Trie()
        for word in words:
           self.trie.addWord(word)
        
        self.result = []
        self.board = board

        root = self.trie.root 

        for i in range(len(self.board)):
            for j in range(len(self.board[0])):
                if self.board[i][j] in root:
                    self.search((i, j), root, set(), [])
        
        return self.result
    
    def search(self, position: (int, int), node: dict, visited: Set, path: list) -> None:
        
        i, j = position
        char = self.board[i][j]
        path.append(char)
        visited.add(position)

        response = self.trie.getNode(char, node)
        if response is None:
            visited.remove(position)
            path.pop()
            return
        
        isWord, nextNode = response

        if isWord:
            self.result.append(nextNode.pop('_'))
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        for x, y in directions:
            newI, newJ = x+i, y+j

            if 0 <= newI < len(self.board) and 0 <= newJ < len(self.board[0]):
                if (newI, newJ) not in visited and self.board[newI][newJ] in nextNode:
                    self.search((newI, newJ), nextNode, visited, path)
        
        visited.remove(position)
        path.pop()

        return