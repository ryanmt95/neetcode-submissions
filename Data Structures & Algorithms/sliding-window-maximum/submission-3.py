from sortedcontainers import SortedList

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:


        window = SortedList(nums[0:k])
        result = []

        for i in range(0, len(nums)-k+1):
            result.append(window[-1])
            
            window.remove(nums[i])
            if i+k < len(nums):
                window.add(nums[i+k])
        
        return result
        