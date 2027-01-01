from typing import Optional

class Solution:
    def reverseKGroup(
        self, head: Optional[ListNode], k: int
    ) -> Optional[ListNode]:
        if head is None or k == 1:
            return head

        new_head: Optional[ListNode] = None
        prev_tail: Optional[ListNode] = None
        cur: Optional[ListNode] = head
        rng_k = range(k)

        while cur is not None:
            group_start = cur
            prev: Optional[ListNode] = None
            for _ in rng_k:
                if cur is None:
                    # Fewer than k nodes left: reverse the partial tail back
                    cur = prev
                    prev = None
                    while cur is not None:
                        nxt = cur.next
                        cur.next = prev
                        prev = cur
                        cur = nxt
                    if prev_tail is not None:
                        prev_tail.next = prev
                        return new_head
                    return prev
                nxt = cur.next
                cur.next = prev
                prev = cur
                cur = nxt

            if prev_tail is not None:
                prev_tail.next = prev
            else:
                new_head = prev
            prev_tail = group_start

        return new_head