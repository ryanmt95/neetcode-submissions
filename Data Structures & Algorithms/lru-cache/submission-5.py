# We shall be using an Ordered Dictionary here. This is because
# it enables us to store key value pairs in the order that we 
# inserted them. It also allows us to rearrange the order, e.g. 
# in the scenario where a key is looked up, we can rearrange it 
# so that the key is the last in the list. 

# In the context of the Ordered Dictionary, the left of the list 
# will be the least recently used, and the right will be the most recently 
# used. A hashmap is used, so that the look up of each node in the OrderedDict
# using a key, will be in O(1) time. 

# For the get operation, if the key exists in the OrderedDict, we update the 
# node in the list to the right most end, indicating that it is recently used. 
# we also return the value of the node. 

# For the put operation, if the key exists, we update the value. If not, we insert 
# a new node in the list with the key value pair. This node will be updated to the 
# right most end of the list, since it is the most recently used node. 
# If the length of the OrderedDict exceeds capacity, we pop the least recently used
# node from the OrderedDict

# The put and get operations take O(1) time complexity respectively. This is because 
# looking up a dictionary takes O(1) time. Also remove a node, and inserting a node
# at the end of a linkedlist take O(1) time as well. 

from collections import OrderedDict

class LRUCache:

    def __init__(self, capacity: int):
        
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key in self.cache:
            self.cache.move_to_end(key)
            return self.cache[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = value
            self.cache.move_to_end(key)
            return
        
        self.cache[key] = value

        if len(self.cache) > self.capacity:
            node = self.cache.popitem(last=False)
        
