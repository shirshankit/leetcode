from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        if len(s) <= k:
            return 0

        cnt = Counter(s)
        rem = len(cnt) - k
        if rem <= 0:
            return 0

        return sum(sorted(cnt.values())[:rem])