"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        old_to_new = {None: None}

        cur = head
        while cur:
            old_to_new[cur] = old_to_new.get(cur, Node(0))
            old_to_new[cur.next] = old_to_new.get(cur.next, Node(0))
            old_to_new[cur.random] = old_to_new.get(cur.random, Node(0))

            new = old_to_new[cur]
            new.val = cur.val
            new.next = old_to_new[cur.next]
            new.random = old_to_new[cur.random]

            cur = cur.next

        return old_to_new[head]