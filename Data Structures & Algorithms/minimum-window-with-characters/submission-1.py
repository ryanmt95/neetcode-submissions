class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        isFound = False
        shortestSubstring = s
        left = 0

        charMap = defaultdict(int)
        for index, char in enumerate(t):
            if char not in charMap:
                charMap[char] = 0
            charMap[char] += 1
        
        for index, char in enumerate(s):
            if char in charMap:
                charMap[char] -= 1
            
            while self.isSubstring(charMap):
                if s[left] in charMap:
                    leftChar = s[left]
                    if charMap[leftChar] >= 0:
                        break
                    else: 
                        charMap[leftChar] += 1
                        left += 1
                else:
                    left += 1
            
            substring = s[left: index+1]
            if len(substring) <= len(shortestSubstring) and self.isSubstring(charMap):
                isFound = True
                shortestSubstring = substring
        
        print(shortestSubstring, isFound)
        return shortestSubstring if isFound else ""
    
    def isSubstring(self, charMap: dict) -> bool:

        for count in charMap.values():
            if count > 0:
                return False
        
        return True
