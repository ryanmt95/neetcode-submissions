class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        if len(nums) == 0:
            return [[]]

        permutations = self.permute(nums[1:])
        num = nums[0]

        result = []
        for permutation in permutations:
            for i in range(len(permutation) + 1):
                newPermute = permutation.copy()
                newPermute.insert(i, num)
                result.append(newPermute)
        
        return result
