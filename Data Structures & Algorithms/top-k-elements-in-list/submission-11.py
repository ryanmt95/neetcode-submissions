class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = defaultdict(int)

        for num in nums:
            counter[num] += 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for num, count in counter.items():
            bucket[count].append(num)
        
        result = []
        index = len(nums)
        while len(result) < k:
            for num in bucket[index]:
                if len(result) < k:
                    result.append(num)

            index -= 1
        return result