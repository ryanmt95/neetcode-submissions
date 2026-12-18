class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        counter = Counter(tasks)
        heap = [-count for _, count in counter.items()]
        heapq.heapify(heap)

        queue = deque()
        time = 0

        while heap or queue:
            time += 1

            if heap:
                count = heapq.heappop(heap)
                count += 1

                if count < 0:
                    queue.append((count, time+n))
            else:
                time = queue[0][1]
            
            if queue and time == queue[0][1]:
                count, _ = queue.popleft()
                heapq.heappush(heap, count)
        
        return time