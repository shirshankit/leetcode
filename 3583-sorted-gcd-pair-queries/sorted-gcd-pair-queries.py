from bisect import bisect_right
from itertools import accumulate

class Solution:
    def gcdValues(self, nums: list[int], queries: list[int]) -> list[int]:
        M = max(nums)
        if M == 1:
            return [1] * len(queries)

        cnt = [0] * (M + 1)
        for x in nums:
            cnt[x] += 1

        half = M >> 1
        gcd_cnt = [0] * (M + 1)

        # g > M // 2 has no multiples <= M other than itself
        for g in range(half + 1, M + 1):
            c = cnt[g]
            if c > 1:
                gcd_cnt[g] = c * (c - 1) >> 1

        # Reverse inclusion-exclusion for g in [2, M // 2]
        for g in range(half, 1, -1):
            c = sum(cnt[g::g])
            if c > 1:
                gcd_cnt[g] = (c * (c - 1) >> 1) - sum(gcd_cnt[g << 1 :: g])

        # Remaining pairs must have GCD == 1
        n = len(nums)
        gcd_cnt[1] = (n * (n - 1) >> 1) - sum(gcd_cnt)

        pref = list(accumulate(gcd_cnt))
        br = bisect_right
        return [br(pref, q) for q in queries]