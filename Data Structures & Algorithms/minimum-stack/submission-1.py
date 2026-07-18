class MinStack:

    def __init__(self):
        self.minStack = []
        self.minElem = float("inf")

    def push(self, val: int) -> None:
        self.minStack.append(val)
        self.minElem = val if self.minElem is None else min(self.minElem, val)

    def pop(self) -> None:
        lastElem = self.minStack[-1]
        self.minStack.pop()
        if lastElem == self.minElem:
            if len(self.minStack) >= 1:
                self.minElem = min(self.minStack)
            else:
                self.minElem = None
        

    def top(self) -> int:
        return self.minStack[-1]

    def getMin(self) -> int:
        return self.minElem
