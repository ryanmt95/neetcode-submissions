# Solution: The idea is to create a window with a left,
# and right pointer. There will be no repeating characters 
# within the window. 
# We will iterate the right pointer. If the character of the 
# pointer exists in the window, increment the left pointer 
# until the duplicate character is not contained in the window. 
# The longest substring will be the length of the longest window 
# while iterating the right pointer.
# The time complexity is O(n). Space complexity is O(1) 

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