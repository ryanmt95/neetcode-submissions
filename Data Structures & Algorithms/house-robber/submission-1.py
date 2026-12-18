class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 2:
            return max(nums)

        cache = [0, nums[0], nums[1]]

        for i in range(2, len(nums)):
            money = nums[i] + max(cache[-2], cache[-3])
            cache.append(money)
        
        return max(cache[-1], cache[-2])