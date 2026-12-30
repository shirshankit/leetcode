from collections import Counter
from itertools import islice

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        if len(cnt) < k:
            return ""
        return next(islice((s for s, c in cnt.items() if c == 1), k - 1, k), "")