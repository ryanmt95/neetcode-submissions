class Solution:
    def trap(self, height: List[int]) -> int:
        
        left = []
        leftMax = 0

        for h in height:
            leftMax = max(leftMax, h)
            left.append(leftMax)
        
        right = []
        rightMax = 0

        for h in reversed(height):
            rightMax = max(rightMax, h)
            right.append(rightMax)
        
        right = list(reversed(right))

        result = []
        total = 0

        for leftMax, rightMax, h in zip(left, right, height):
            total += min(leftMax, rightMax) - h
        
        return total
            