class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numCounter = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]

        for num, count in numCounter.items():
            buckets[count].append(num)
        
        result = []
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result
        
        return result