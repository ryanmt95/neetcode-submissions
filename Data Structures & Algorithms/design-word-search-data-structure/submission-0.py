class WordDictionary:

    def __init__(self):
        
        self.root = dict()

    def addWord(self, word: str) -> None:
        
        node = self.root 

        for c in word:
            if c not in node:
                node[c] = dict()
            
            node = node[c]

        node['_'] = dict() 

    def search(self, word: str) -> bool:

        return self.dfs(word, self.root, 0)
        
    def dfs(self, word: str, node: dict, index: int) -> bool:
        
        if index == len(word):
            return True if '_' in node else False

        char = word[index]
        if char == '.':
            for key in node:
                if key == '_':
                    continue
                
                isWord = self.dfs(word, node[key], index+1)
                if isWord:
                    return True
            
            return False
        else:
            if char not in node:
                return False
            
            return self.dfs(word, node[char], index+1)
