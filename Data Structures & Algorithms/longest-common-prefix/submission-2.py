class Trie:
    def __init__(self):
        self.root = dict()
    
    def add(self, word: str):
        node = self.root 

        for c in word:
            if c not in node:
                node[c] = dict()
            
            node = node[c]
        
        node["_"] = dict()

        return
    
    def longestPrefix(self) -> str:

        prefix = ""
        node = self.root

        while len(node.keys()) == 1:
            key = list(node.keys())[0]

            if key == "_":
                break
            node = node[key]
            prefix += key
        
        return prefix


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        trie = Trie()
        for word in strs:
            trie.add(word)
        
        return trie.longestPrefix()

