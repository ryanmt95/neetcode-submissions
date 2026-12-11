class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numMap = defaultdict(int)
        maxLength = 0

        for num in nums:
            if numMap[num] == 0:
                leftLength = numMap[num-1]
                rightLength = numMap[num+1]

                newLength = leftLength + rightLength + 1
                maxLength = max(maxLength, newLength)

                numMap[num] = newLength
                numMap[num - leftLength] = newLength
                numMap[num + rightLength] = newLength

        return maxLength

