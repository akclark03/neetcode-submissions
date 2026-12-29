# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        sz, cur = 0, head
        while cur:
            cur = cur.next
            sz += 1

        if n == sz:
            return head.next

        cur = head
        i = 1
        while sz - i > n and cur.next:
            cur = cur.next
            i += 1
        cur.next = cur.next.next
        return head