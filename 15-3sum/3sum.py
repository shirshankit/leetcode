from bisect import bisect_left
from collections import Counter

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        cnt = Counter(nums)
        res: list[list[int]] = []

        if cnt[0] >= 3:
            res.append([0, 0, 0])

        neg = sorted(x for x in cnt if x < 0)
        pos = sorted(x for x in cnt if x > 0)
        if not neg or not pos:
            return res

        for z in pos:
            if cnt[z] >= 2 and -2 * z in cnt:
                res.append([-2 * z, z, z])

        for x in neg:
            if cnt[x] >= 2 and -2 * x in cnt:
                res.append([x, x, -2 * x])

            lo = bisect_left(pos, ((-x) >> 1) + 1)
            hi = bisect_left(pos, -2 * x)
            for z in pos[lo:hi]:
                y = -(x + z)
                if y in cnt:
                    res.append([x, y, z])

        return res