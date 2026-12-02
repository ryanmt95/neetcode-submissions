class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        self.result = []
        self.nums = nums
        self.target = target

        self.search([], 0, 0)

        return self.result

    def search(self, subset, index, total):

        if total == self.target:
            self.result.append(subset[:])
            return

        if index == len(self.nums) or total > self.target:
            return

        subset.append(self.nums[index])
        self.search(subset, index, total + self.nums[index])

        subset.pop()
        self.search(subset, index+1, total)

        return