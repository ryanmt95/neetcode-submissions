class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        left = 0
        charSet = set()
        maxLength = 0

        for char in s:
            while char in charSet:
                charSet.remove(s[left])
                left += 1
            
            charSet.add(char)
            maxLength = max(maxLength, len(charSet))
        
        return maxLength