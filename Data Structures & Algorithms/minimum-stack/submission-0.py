class MinStack:

    def __init__(self):
        self.ls = list()
        self.mi = list()
    def push(self, val: int) -> None:
        self.ls.append(val)
        val = min(val, self.mi[-1] if self.mi else val)
        self.mi.append(val)
    def pop(self) -> None:
        print(self.ls.pop())
        print(self.mi.pop())
    def top(self) -> int:
        return self.ls[-1]
    def getMin(self) -> int:
        return self.mi[-1]
        
