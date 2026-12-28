# [0:1]
# [1:2]
# [1:2, 2:1]
# [1:2, 2:1, 3:0]
# [4:4]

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
