class MyQueue:

    def __init__(self):
        self.stack = deque()
        self.stack2 = deque()

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        if self.stack2:
            return self.stack2.pop()
        
        while self.stack:
            num = self.stack.pop()
            self.stack2.append(num)
        
        return self.stack2.pop()

    def peek(self) -> int:
        if not self.stack2:
            while self.stack:
                num = self.stack.pop()
                self.stack2.append(num)

        print(self.stack)
        print(self.stack2)
        if self.stack2:
            return self.stack2[-1]

    def empty(self) -> bool:
        return len(self.stack) == 0 and len(self.stack2) == 0


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()