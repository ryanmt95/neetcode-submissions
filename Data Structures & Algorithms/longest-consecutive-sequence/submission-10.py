class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        maxLength = 0

        for num in numSet:
            if num - 1 not in numSet:
                length = 0
                x = num

                while x in numSet:
                    length += 1
                    x += 1
                
                maxLength = max(length, maxLength)
        
        return maxLength