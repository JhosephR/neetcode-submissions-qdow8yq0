# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        curr = dummy

        for _ in range(left - 1):
            curr = curr.next

        prev = None
        leftPrev = curr
        start = curr = curr.next

        for _ in range(right - left + 1):
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        
        leftPrev.next = prev
        start.next = curr
        return dummy.next