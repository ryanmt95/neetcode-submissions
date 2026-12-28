# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        
        dummy = ListNode(0)
        dummy.next = head
        nodes = deque([head])
        
        node = head
        count = k
        end = None

        while node:
            node = node.next 
            count = (count + 1) % k

            if count == 0 and node:
                nodes.append(node)
        
        lastNode = nodes[-1]
        for _ in range(k-1):
            lastNode = lastNode.next
            if not lastNode:
                end = nodes[-1]
                nodes.pop()
                break

        prevNode = dummy

        while len(nodes) > 0:
            node = nodes.popleft()
            start = node
            prev = None
            
            for _ in range(k):
                temp = node 
                node = node.next

                temp.next = prev
                prev = temp
            
            prevNode.next = prev
            prevNode = start
        
        start.next = end
        return dummy.next

