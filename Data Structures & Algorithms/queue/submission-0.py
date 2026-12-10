class Node:

    def __init__(self, value, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next

class Deque:
    
    def __init__(self):
        self.head = None
        self.tail = None

    def isEmpty(self) -> bool:
        return self.head is None and self.tail is None

    def append(self, value: int) -> None:
        n = Node(value)
        if self.isEmpty():
            self.head = n
            self.tail = n
        else:
            self.tail.next = n
            n.prev = self.tail
            self.tail = n


    def appendleft(self, value: int) -> None:
        n = Node(value)
        if self.isEmpty():
            self.head = n
            self.tail = n
        else:
            self.head.prev = n
            n.next = self.head
            self.head = n

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        if self.head == self.tail:
            n = self.head
            self.head = None
            self.tail = None
            return n.value
        n = self.tail
        self.tail = self.tail.prev
        self.tail.next = None
        return n.value

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        if self.head == self.tail:
            n = self.head
            self.head = None
            self.tail = None
            return n.value
        n = self.head
        self.head = self.head.next
        self.head.prev = None
        return n.value