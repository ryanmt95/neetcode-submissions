class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        if len(cost) <= 2:
            return min(cost)

        cache = [cost[0], cost[1]]

        for i in range(2, len(cost)):
            minCost = cost[i] + min(cache[-1], cache[-2])
            cache.append(minCost)
        
        return min(cache[-1], cache[-2])

