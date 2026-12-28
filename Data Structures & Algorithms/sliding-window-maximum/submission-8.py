# The idea of this solution is to keep a monotonic deque that stores  
# the indices of the nums list in non-increasing order from front to back. 
# At each iteration, the left of the deque would store the index of 
# maximum value within the window. 

# [1, 2, 3]
# [4] 

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        window = deque()
        result = []

        for index, num in enumerate(nums):
            if window and window[0] <= index-k:
                window.popleft()
            
            while window and nums[window[-1]] < num:
                window.pop()

            window.append(index)

            if index >= k-1:
                result.append(nums[window[0]])
        
        return result
