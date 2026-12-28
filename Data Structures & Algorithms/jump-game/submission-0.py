class Solution:
    def canJump(self, nums: List[int]) -> bool:
        

        maxJump = 0

        for index, num in enumerate(nums):
            if maxJump < index:
                return False

            maxJump = max(maxJump, index+num)
        
        return True

