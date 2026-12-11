class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        leftMultiples = [nums[0]]
        for num in nums[1:]:
            leftMultiples.append(leftMultiples[-1] * num)
        

        rightMultiples = deque()
        multiple = 1
        for num in nums[::-1]:
            multiple *= num
            rightMultiples.appendleft(multiple)
        
        result = []
        for i in range(len(nums)):
            leftMultiple = 1
            rightMultiple = 1

            leftIndex = i - 1
            rightIndex = i + 1

            if leftIndex >= 0:
                leftMultiple *= leftMultiples[leftIndex]
            
            if rightIndex < len(nums):
                rightMultiple *= rightMultiples[rightIndex]

            result.append(leftMultiple * rightMultiple)

        return result

