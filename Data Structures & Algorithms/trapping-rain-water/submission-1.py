class Solution:
    def trap(self, height: List[int]) -> int:
        
        leftHeights = []
        leftMax = 0

        for h in height:
            leftMax = max(leftMax, h)
            leftHeights.append(leftMax)

        rightHeights = []
        rightMax = 0

        for h in reversed(height):
            rightMax = max(rightMax, h)
            rightHeights.append(rightMax)
        
        rightHeights = list(reversed(rightHeights))

        totalWater = 0

        for i in range(len(height)):
            water = min(leftHeights[i], rightHeights[i]) - height[i]
            totalWater += water
        
        return totalWater