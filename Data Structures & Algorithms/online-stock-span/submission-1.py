class StockSpanner:

    def __init__(self):

        self.stack = []

        self.entries = []

        self.idx = 0
        

    def next(self, price: int) -> int:

        ret = 1

        while self.stack and self.entries[self.stack[-1]] <= price:

            last = self.stack.pop()

        if self.stack:

            ret = self.idx - self.stack[-1]
        
        else:

            ret = self.idx + 1

        self.entries.append(price)

        self.stack.append(self.idx)

        self.idx += 1

        return ret
        

# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)