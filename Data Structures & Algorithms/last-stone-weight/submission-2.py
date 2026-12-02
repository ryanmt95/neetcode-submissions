class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        print(heap)

        while len(heap) > 1:
            first = heapq.heappop(heap)
            second = heapq.heappop(heap)

            result = abs(first - second)

            print(result)
            if result > 0:
                heapq.heappush(heap, -result)
            
        
        return -heap[0] if heap else 0
