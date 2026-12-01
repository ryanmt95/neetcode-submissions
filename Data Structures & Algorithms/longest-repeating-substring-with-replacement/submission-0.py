class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        maxLength = 0
        charSet = set(s)

        for c in charSet:
            left, count = 0, 0

            for right in range(len(s)):
                if s[right] == c:
                    count += 1
                
                while right - left + 1 - count > k:
                    if s[left] == c:
                        count -= 1
                    
                    left += 1
                
                maxLength = max(maxLength, right - left + 1)
        
        return maxLength
