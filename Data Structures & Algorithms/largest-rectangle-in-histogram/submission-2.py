# leftStack: [1, 2]
# left: [-1, -1, 1]

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        leftStack = []
        left = []

        for index, height in enumerate(heights): 
            while leftStack and heights[leftStack[-1]] >= height:
                leftStack.pop()
            
            if leftStack:
                left.append(leftStack[-1] + 1)
            else: 
                left.append(0)

            leftStack.append(index)

        rightStack = []
        right = []
        for i in range(len(heights)-1, -1, -1):
            height = heights[i]
            while rightStack and heights[rightStack[-1]] >= height: 
                rightStack.pop()
            
            if rightStack:
                right.append(rightStack[-1] - 1)
            else:
                right.append(len(heights)-1)
            
            rightStack.append(i)
        right = list(reversed(right))

        maxArea = 0
        for i in range(len(heights)):
            area = (right[i] - left[i] + 1) * heights[i]
            maxArea = max(maxArea, area)
        
        return maxArea
        