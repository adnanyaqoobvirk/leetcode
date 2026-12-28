class MaxStack:

    def __init__(self):
        self.stack = []
        self.heap = []
        self.set = set()
        self.nxt_id = -1
        
    def _cleaup(self):
        while self.stack and self.stack[-1][0] in self.set:
            self.stack.pop()
            
        while self.heap and self.heap[0][1] in self.set:
            heappop(self.heap)

    def push(self, x: int) -> None:
        self.stack.append((self.nxt_id, x))
        heappush(self.heap, (-x, self.nxt_id))
        self.nxt_id -= 1

    def pop(self) -> int:
        eid, val = self.stack[-1]
        self.set.add(eid)
        self._cleaup()
        return val

    def top(self) -> int:
        return self.stack[-1][1]

    def peekMax(self) -> int:
        return -self.heap[0][0]

    def popMax(self) -> int:
        val, eid = self.heap[0]
        self.set.add(eid)
        self._cleaup()
        return -val

# Your MaxStack object will be instantiated and called as such:
# obj = MaxStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.peekMax()
# param_5 = obj.popMax()