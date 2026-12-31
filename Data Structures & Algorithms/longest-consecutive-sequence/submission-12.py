class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        maxCount = 0

        for num in numSet:
            if num - 1 not in numSet:
                count = 0
                curr = num
                while curr in numSet:
                    curr += 1
                    count += 1
                
                maxCount = max(count, maxCount)
        
        return maxCount