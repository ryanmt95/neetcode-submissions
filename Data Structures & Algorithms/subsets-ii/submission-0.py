class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        self.nums = sorted(nums)
        self.result = []

        self.search([], 0)
        return self.result
    
    def search(self, subset, index):

        if index == len(self.nums):
            self.result.append(subset.copy())
            return
        
        subset.append(self.nums[index])
        self.search(subset, index+1)
        subset.pop()

        newIndex = index+1
        while newIndex < len(self.nums) and self.nums[newIndex] == self.nums[index]:
            newIndex += 1
        
        self.search(subset, newIndex)

        return 