class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        k_total = k * sum(cost)

        # Lower convex hull of lines y = m * x + b (strictly decreasing slopes m)
        hm = [0]
        hb = [0]
        head = 0

        p = 0
        c = 0
        cur = 0

        for num, cst in zip(nums, cost):
            p += num
            c += cst
            x = p + k

            # Pop lines from the front that are permanently dominated at x
            while (
                head + 1 < len(hm)
                and hm[head + 1] * x + hb[head + 1] <= hm[head] * x + hb[head]
            ):
                head += 1

            cur = p * c + k_total + hm[head] * x + hb[head]
            m3 = -c

            # Maintain lower-envelope convexity by popping redundant back lines
            while (
                len(hm) - head >= 2
                and (cur - hb[-1]) * (hm[-2] - hm[-1])
                <= (hb[-1] - hb[-2]) * (hm[-1] - m3)
            ):
                hm.pop()
                hb.pop()

            hm.append(m3)
            hb.append(cur)

        return cur