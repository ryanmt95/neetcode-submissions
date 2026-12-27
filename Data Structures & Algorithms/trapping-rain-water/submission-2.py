class Solution:
    def trap(self, height: List[int]) -> int:
        
        left, right = 0, len(height)-1
        water = 0

        leftMax, rightMax = height[left], height[right]

        while left < right:

            if height[left] < height[right]:
                left += 1
                water += max(leftMax - height[left], 0)
                leftMax = max(leftMax, height[left])
            
            else: 
                right -= 1 
                water += max(rightMax - height[right], 0)
                rightMax = max(rightMax, height[right])
        
        return water