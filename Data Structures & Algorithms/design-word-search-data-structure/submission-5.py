class WordDictionary:

    def __init__(self):
        self.root = dict()

    def addWord(self, word: str) -> None:
        
        node = self.root

        for char in word:
            if char not in node: 
                node[char] = dict()

            node = node[char]
        
        node['_'] = dict()

    def search(self, word: str) -> bool:

        return self.searchTrie(word, self.root, 0)
        
    def searchTrie(self, word: str, node: dict, index: int) -> bool:

        if index == len(word):
            return True if '_' in node else False
        
        char = word[index]
        if char == '.':
            for key, newNode in node.items():
                if key != '_':
                    isWord = self.searchTrie(word, newNode, index+1)

                    if isWord:
                        return True
        
        elif char in node: 
            return self.searchTrie(word, node[char], index+1)
        
        return False
