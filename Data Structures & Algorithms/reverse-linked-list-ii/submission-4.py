# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = leftL = ListNode(0, head)
        curr = head

        for _ in range(left - 1):
            leftL, curr = curr, curr.next

        prev = None
        for _ in range(right - left + 1):
            next = curr.next
            curr.next = prev
            prev, curr = curr, next

        leftL.next.next = curr
        leftL.next = prev
        return dummy.next