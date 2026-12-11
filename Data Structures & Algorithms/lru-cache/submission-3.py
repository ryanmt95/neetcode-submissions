class Node:
    def __init__(self, key, value):

        self.key, self.value = key, value
        self.prev, self.next = None, None

class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.cache = dict()
        self.left, self.right = Node(0, 0), Node(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node: Node) -> None:
        prev, next = node.prev, node.next
        prev.next = next
        next.prev = prev

        return
    
    def insert(self, node: Node) -> None:
        prev, next = self.right.prev, self.right

        prev.next, next.prev = node, node
        node.prev, node.next = prev, next

        return

    def get(self, key: int) -> int:
        
        print('get', key)
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)

            return node.value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        node = Node(key, value)
        self.insert(node)
        self.cache[key] = node

        if len(self.cache) > self.capacity:
            node = self.left.next
            self.remove(node)

            self.cache.pop(node.key)
        
        return 
        
