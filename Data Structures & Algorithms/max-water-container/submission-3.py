# Start with two pointers at the ends of the list. The area of the 
# container will be the minimum of the two heights mulitplied by the 
# distance between them. 
# Following that, to find a larger area, we move the pointer for the 
# lower height. Moving the pointer with the larger height cannot 
# result in a larger area. This continues until both pointers meet. 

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
