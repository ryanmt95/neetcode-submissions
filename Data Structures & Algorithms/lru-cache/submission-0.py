class Node:

    def __init__(self, key, value):

        self.key, self.value = key, value
        self.prev, self.next = None, None

class LRUCache:

    def __init__(self, capacity: int):

        self.capacity = capacity
        self.cache = dict()
        
        self.right, self.left = Node(0, 0), Node(0, 0)
        self.right.prev, self.right.next = self.left, None
        self.left.prev, self.left.next = None, self.right
    
    def insert(self, node: Node) -> None:

        prev, next = self.right.prev, self.right

        prev.next, next.prev = node, node
        node.prev, node.next = prev, next

        return
    
    def remove(self, node: Node) -> None:

        prev, next = node.prev, node.next

        prev.next, next.prev = next, prev

        return

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)

            return node.value
        
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)

        self.cache[key] = Node(key, value)        
        self.insert(self.cache[key])

        if len(self.cache.keys()) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            self.cache.pop(lru.key)
        return
