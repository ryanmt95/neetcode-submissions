class Solution:
    def climbStairs(self, n: int) -> int:
        
        cache = [1, 1]

        for i in range(n-1):
            cache.append(cache[-1] + cache[-2])
        
        return cache[n]

