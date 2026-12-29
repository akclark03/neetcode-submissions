# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        nodes = dict()
        cur = head
        i = 0
        while cur:
            nodes[i] = cur
            i += 1
            cur = cur.next
        l, r = 0, i - 1
        while l < r:
            nodes[l].next = nodes[r]
            nodes[r].next = nodes[l + 1]
            l += 1
            r -= 1
        nodes[l].next = None