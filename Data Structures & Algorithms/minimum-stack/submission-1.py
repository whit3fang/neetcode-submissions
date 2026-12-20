class MinStack:

    def __init__(self):
        self.minVal = float('inf')
        self.s = []
        

    def push(self, val: int) -> None:
        if val < self.minVal:
            self.minVal = val
        self.s.append(val)

    def pop(self) -> None:
        if not self.s:
            return None
        
        val = self.s.pop()

        if val == self.minVal:
            self.minVal = min(self.s) if self.s else float('inf')

    def top(self) -> int:
        return self.s[-1]
        

    def getMin(self) -> int:
        return self.minVal
        
