class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        self.nums = nums
        self.result = []
        
        self.search([], 0)

        return self.result
    
    def search(self, subset: List[int], index):

        if index == len(self.nums):
            self.result.append(subset.copy())
            return
        
        self.search(subset, index+1)

        subset.append(self.nums[index])
        self.search(subset, index+1)
        subset.pop()

        return