class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heap = [-weight for weight in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            stone1 = heapq.heappop(heap)
            stone2 = heapq.heappop(heap)

            remains = abs(stone1 - stone2)

            if remains:
                heapq.heappush(heap, -remains)
        
        return -heap[0] if heap else 0