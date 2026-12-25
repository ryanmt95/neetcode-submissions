class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numMap = defaultdict(int)
        maxLength = 0

        for num in nums:

            if numMap[num] == 0:
                leftLength = numMap[num-1]
                rightLength = numMap[num+1]
                length = leftLength + rightLength + 1  

                numMap[num-leftLength] = length
                numMap[num+rightLength] = length
                numMap[num] = length

                maxLength = max(maxLength, length)
        return maxLength