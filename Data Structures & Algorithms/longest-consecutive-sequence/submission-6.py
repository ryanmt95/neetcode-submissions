class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        maxLength = 0

        for num in numSet:
            if num - 1 not in numSet:
                length = 0
                pointer = num

                while pointer in numSet:
                    length += 1
                    pointer += 1
                
                maxLength = max(maxLength, length)
        
        return maxLength
