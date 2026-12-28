from bisect import bisect_right

class TimeMap:

    def __init__(self):
        
        self.cache = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        self.cache[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        
        if key in self.cache:
            index = bisect_right(self.cache[key], timestamp, key=lambda x: x[0]) - 1

            return self.cache[key][index][1] if index >= 0 else ""
        
        return ""