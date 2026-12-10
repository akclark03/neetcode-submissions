class LinkedNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next_node = next_node

class LinkedList:
    
    def __init__(self):
        self.head = LinkedNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        curr = self.head.next_node
        i = 0
        while curr is not None:
            if index == i:
                return curr.val
            curr = curr.next_node
            i += 1
        return -1

    def insertHead(self, val: int) -> None:
        node = LinkedNode(val, self.head.next_node)
        if node.next_node is None:
            self.tail = node
        self.head.next_node = node


    def insertTail(self, val: int) -> None:
        node = LinkedNode(val)
        self.tail.next_node = node
        self.tail = node

    def remove(self, index: int) -> bool:
        prev = self.head
        curr = self.head.next_node
        i = 0
        while curr is not None:
            if index == i:
                prev.next_node = curr.next_node
                if curr == self.tail:
                    self.tail = prev
                return True
            prev = curr
            curr = curr.next_node
            i += 1
        return False
            

    def getValues(self) -> List[int]:
        vals = []
        curr = self.head.next_node
        while curr is not None:
            vals.append(curr.val)
            curr = curr.next_node
        return vals
