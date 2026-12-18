class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        self.nums = nums
        self.index = len(nums)-k

        value = self.pivotSearch(0, len(nums)-1)
        return value
    
    def pivotSearch(self, left, right):

        pivotValue = self.nums[right]
        p = left

        for i in range(left, right):
            if self.nums[i] <= pivotValue:
                self.nums[p], self.nums[i] = self.nums[i], self.nums[p]
                p += 1
        
        self.nums[right], self.nums[p] = self.nums[p], self.nums[right]

        if p == self.index:
            return self.nums[p]
        
        elif self.index < p:
            return self.pivotSearch(left, p-1)
        
        elif self.index > p:
            return self.pivotSearch(p+1, right)
            
