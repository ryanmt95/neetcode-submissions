class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        prefix = strs[0]

        for word in strs[1:]:
            index = 0
            while index <= len(word):
                if index == len(word):
                    prefix = word
                if index >= len(prefix) or prefix[index] != word[index]:
                    prefix = word[:index]
                    break

                index += 1
            
        return prefix