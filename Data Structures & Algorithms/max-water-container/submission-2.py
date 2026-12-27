# intuition: we begin with two pointers at either ends of the list. 
# The area for the container would be the min of the pointers multiplied
# by the distance between them. 
# We then move the pointer with the lower height. This is because 
# moving the pointer with the bigger height will always result in a smaller 
# area. So if two pointers exist that contain a bigger area, it would 
# not be with the pointer with the lower height. 

# Time complexity: O(n)
# Space complexity: O(1)
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left, right = 0, len(heights)-1
        maxArea = 0

        while left < right: 
            area = min(heights[left], heights[right]) * (right - left)
            maxArea = max(area, maxArea)

            if heights[left] < heights[right]:
                left += 1
            else: 
                right -= 1
        
        return maxArea
