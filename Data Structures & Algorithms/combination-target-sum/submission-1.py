class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        self.nums = nums
        self.target = target
        self.result = []

        self.search(0, [], 0)

        return self.result
    
    def search(self, total, subset, index):

        if total == self.target:
            self.result.append(subset.copy())
            return

        if total > self.target or index == len(self.nums):
            return
        
        subset.append(self.nums[index])
        self.search(total + self.nums[index], subset, index)
        subset.pop()

        self.search(total, subset, index+1)

        return