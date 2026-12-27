# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        node = dummy

        heap = []
        for index, listNode in enumerate(lists): 
            if listNode:
                heapq.heappush(heap, (listNode.val, index, listNode))
        
        while heap:
            val, index, nextNode = heapq.heappop(heap)

            node.next = nextNode 
            node = node.next

            nextNode = nextNode.next

            if nextNode:
                heapq.heappush(heap, (nextNode.val, index, nextNode))
        
        return dummy.next