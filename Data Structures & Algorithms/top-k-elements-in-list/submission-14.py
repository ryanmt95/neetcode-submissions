class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = Counter(nums)
        buckets = [[] for _ in range(len(nums)+1)]

        for num, count in counter.items():
            buckets[count].append(num)

        result = []
        for bucket in reversed(buckets):
            for num in bucket:
                result.append(num)

                if len(result) == k:
                    return result

        return []