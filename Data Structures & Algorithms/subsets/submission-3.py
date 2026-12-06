class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        self.nums = nums
        self.result = []

        self.search([], 0)

        return self.result
    
    def search(self, subset, index):
        if index == len(self.nums):
            self.result.append(subset[:])
            return 
        
        subset.append(self.nums[index])
        self.search(subset, index+1)
        subset.pop()

        self.search(subset, index+1)

        return
