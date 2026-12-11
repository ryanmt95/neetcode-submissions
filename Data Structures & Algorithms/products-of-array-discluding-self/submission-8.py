class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = [1 for _ in range(len(nums))]

        prefix = nums[0]

        for i in range(1, len(nums)):
            result[i] *= prefix
            prefix *= nums[i]
        
        suffix = nums[-1]
        for i in range(len(nums)-2, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        
        return result

