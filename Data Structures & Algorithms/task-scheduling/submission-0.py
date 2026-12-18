class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        counter = defaultdict(int)
        for task in tasks:
            counter[task] += 1
        
        heap = [-count for _, count in counter.items()]
        heapq.heapify(heap)

        queue = deque()
        time = 0

        while heap or queue:
            time += 1

            if heap:
                count = heapq.heappop(heap) + 1

                if count < 0:
                    queue.append((count, time+n))
            
            if queue and queue[0][1] == time:
                count, time = queue.popleft()
                heapq.heappush(heap, count)
                    

        return time