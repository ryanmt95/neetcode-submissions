class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        self.result = []
        self.search(nums, [], 0)

        return self.result
    
    def search(self, nums: List[int], subset: List[int], index: int):

        if index == len(nums):
            self.result.append(subset.copy())
            return 
            
        subset.append(nums[index])
        self.search(nums, subset, index+1)
        subset.pop()
        self.search(nums, subset, index+1)

        return
