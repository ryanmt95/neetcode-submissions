# [3, 5, 4, 2, 1, 6]
# minHeap: [4, 5]
# maxHeap: [3]

class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        
        if len(self.minHeap) == 0:
            heapq.heappush(self.minHeap, num)
            return 

        maxHeapVal = -self.maxHeap[0] if self.maxHeap else float('-inf')

        if num >= maxHeapVal:
            heapq.heappush(self.minHeap, num)
        else:
            heapq.heappush(self.maxHeap, -num)
        
        if len(self.minHeap) - len(self.maxHeap) > 1:
            num = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -num)
        elif len(self.maxHeap) - len(self.minHeap) > 1:
            num = -heapq.heappop(self.maxHeap)
            heapq.heappush(self.minHeap, num)

    def findMedian(self) -> float:
        
        if len(self.minHeap) == len(self.maxHeap):
            return (self.minHeap[0] + -self.maxHeap[0])/2
        
        elif len(self.minHeap) > len(self.maxHeap):
            return self.minHeap[0]
        
        else:
            return -self.maxHeap[0]
        
        