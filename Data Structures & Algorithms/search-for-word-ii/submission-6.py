class Trie:
    def __init__(self):

        self.root = dict()
    
    def addWord(self, word: str):
        
        node = self.root

        for char in word: 
            if char not in node: 
                node[char] = dict()
            
            node = node[char]
        
        node['_'] = dict()
    
    def searchNode(self, node: dict, char: str) -> (bool, dict):

        if char in node: 
            node = node[char]

            return (True, node) if '_' in node else (False, node)
        
        else:
            return (False, None)

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        
        trie = Trie()
        for word in words:
            trie.addWord(word)

        self.trie = trie
        self.board = board
        self.result = []

        for i in range(len(board)):
            for j in range(len(board[0])):
                self.searchWord((i, j), trie.root, set(), list())
        
        return self.result
    
    def searchWord(self, loc: tuple(int, int), node: dict, visited: set, path: list):

        i, j = loc
        char = self.board[i][j]

        visited.add(loc)
        path.append(char)

        isWord, nextNode = self.trie.searchNode(node, char)

        if isWord:
            self.result.append("".join(path))
            nextNode.pop("_")

        if nextNode: 
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            for x, y in directions:
                newI, newJ = i+x, j+y

                if 0 <= newI < len(self.board) and 0 <= newJ < len(self.board[0]):
                    nextChar = self.board[newI][newJ]

                    if (newI, newJ) not in visited and nextChar in nextNode:
                        self.searchWord((newI, newJ), nextNode, visited, path)
        
        visited.remove(loc)
        path.pop()

        return
        


        

