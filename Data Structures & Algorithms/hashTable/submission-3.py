class HashTable:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.table = [[] for _ in range(capacity)]

    def insert(self, key: int, value: int) -> None:
        i = key % self.capacity
        bucket = self.table[i]
        for kv in bucket:
            if kv[0] == key:
                kv[1] = value
                return
        bucket.append([key, value])
        self.size += 1
        if self.getSize() / self.getCapacity() >= 0.5:
            self.resize()

    def get(self, key: int) -> int:
        i = key % self.capacity
        bucket = self.table[i]
        for kv in bucket:
            if kv[0] == key:
                return kv[1]
        return -1

    def remove(self, key: int) -> bool:
        i = key % self.capacity
        bucket = self.table[i]
        for kv in bucket:
            if kv[0] == key:
                bucket.remove(kv)
                self.size -= 1
                return True
        return False

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity

    def resize(self) -> None:
        capacity = self.capacity * 2
        table = [[] for _ in range(capacity)]

        for bucket in self.table:
            for kv in bucket:
                i = kv[0] % capacity
                table[i].append(kv)

        del self.table
        self.table = table
        self.capacity = capacity

