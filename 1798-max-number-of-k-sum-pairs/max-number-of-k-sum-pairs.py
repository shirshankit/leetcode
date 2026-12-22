from collections import Counter

class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        cnt = Counter(nums)
        ops = 0

        if not (k & 1):
            ops = cnt[k >> 1] >> 1

        half = (k - 1) >> 1
        for x, c in cnt.items():
            if x <= half:
                other = cnt.get(k - x)
                if other:
                    ops += c if c < other else other

        return ops