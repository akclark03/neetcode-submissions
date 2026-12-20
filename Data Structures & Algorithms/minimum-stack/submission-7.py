class MinStack:

    def __init__(self):
        self.arr = []
        self.mins = []

    def push(self, val: int) -> None:
        self.arr.append(val)
        if len(self.mins) == 0 or val <= self.mins[-1]:
            self.mins.append(val)
            self.minVal = val

    def pop(self) -> None:
        if self.arr[-1] == self.mins[-1]:
            self.mins.pop()
        self.arr.pop()

    def top(self) -> int:
        return self.arr[-1] if len(self.arr) > 0 else None

    def getMin(self) -> int:
        return self.mins[-1] if len(self.mins) > 0 else None
        
