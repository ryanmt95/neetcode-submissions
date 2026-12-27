class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        charSet = set()
        maxLength = 0

        for char in s:
            if char not in charSet: 
                charSet.add(char)
                maxLength = max(maxLength, len(charSet))
            else: 
                while s[left] != char:
                    charSet.remove(s[left])
                    left += 1
                
                left += 1
        
        return maxLength