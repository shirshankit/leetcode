from typing import Optional

class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        first = head
        second = head.next
        new_head = second
        nxt = second.next
        second.next = first
        prev = first
        first = nxt

        while first is not None and first.next is not None:
            second = first.next
            nxt = second.next
            second.next = first
            prev.next = second
            prev = first
            first = nxt

        prev.next = first
        return new_head