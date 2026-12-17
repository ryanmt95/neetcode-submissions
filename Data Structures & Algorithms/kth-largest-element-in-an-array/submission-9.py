class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        self.numList = nums
        self.index = len(nums) - k

        return self.pivotSort(0, len(nums)-1)
    
    def pivotSort(self, left, right):

        pivotValue, p = self.numList[right], left

        for i in range(left, right):
            if self.numList[i] <= pivotValue:
                self.numList[p], self.numList[i] = self.numList[i], self.numList[p]
                p += 1
        
        self.numList[p], self.numList[right] = self.numList[right], self.numList[p]

        if self.index == p:
            return self.numList[p]
        
        elif self.index > p:
            return self.pivotSort(p+1, right)
        
        else:
            return self.pivotSort(left, p-1)