# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        heap = []

        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        
        dummy = ListNode(0)
        node = dummy

        while heap: 
            _, i, nextNode = heapq.heappop(heap)

            node.next = nextNode 

            if nextNode.next is not None: 
                heapq.heappush(heap, (nextNode.next.val, i, nextNode.next))

            node = node.next
        
        return dummy.next

        