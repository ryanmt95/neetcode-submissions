class PrefixTree:

    def __init__(self):
        self.root = dict()

    def insert(self, word: str) -> None:

        node = self.root 

        for c in word:
            if c not in node:
                node[c] = dict()
            
            node = node[c]
        
        node['_'] = dict()

    def search(self, word: str) -> bool:

        node = self.root

        for c in word:
            if c not in node:
                return False
            
            node = node[c]
        
        if '_' in node:
            return True
        else:
            return False
        

    def startsWith(self, prefix: str) -> bool:

        node = self.root 

        for c in prefix:
            if c not in node:
                return False
            
            node = node[c]
        
        return True
        
        