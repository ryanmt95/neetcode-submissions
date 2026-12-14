class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numMap = defaultdict(int)
        maxLength = 0

        for num in nums:
            if numMap[num] == 0:
                leftLength = numMap[num-1]
                rightLength = numMap[num+1]
                length = leftLength + rightLength + 1
                maxLength = max(maxLength, length)

                numMap[num] = length
                numMap[num-leftLength] = length
                numMap[num+rightLength] = length
        
        return maxLength