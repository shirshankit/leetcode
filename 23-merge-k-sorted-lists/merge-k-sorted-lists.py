import heapq
from typing import Optional

class Solution:
    def mergeKLists(
        self, lists: list[Optional[ListNode]]
    ) -> Optional[ListNode]:
        heap = [
            (node.val, i, node)
            for i, node in enumerate(lists)
            if node is not None
        ]
        if not heap:
            return None
        heapq.heapify(heap)
        if len(heap) == 1:
            return heap[0][2]

        dummy = tail = ListNode()
        heappop = heapq.heappop
        heappush = heapq.heappush

        while len(heap) > 1:
            _, i, node = heappop(heap)
            tail.next = node
            tail = node
            nxt = node.next
            if nxt is not None:
                heappush(heap, (nxt.val, i, nxt))

        tail.next = heap[0][2]
        return dummy.next