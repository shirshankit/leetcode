class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        if n == 2:
            return 1

        p = [0] * n
        l, r = 0, -1
        for i in range(n):
            k = 0 if i > r else min(p[l + r - i], r - i)
            while i - k - 1 >= 0 and i + k + 1 < n and s[i - k - 1] == s[i + k + 1]:
                k += 1
            p[i] = k
            if i + k > r:
                l, r = i - k, i + k

        pref = [0] * (n - 1)
        best = 0
        c = 0
        for i in range(n - 1):
            while c + p[c] < i:
                c += 1
            cur = ((i - c) << 1) + 1
            if cur > best:
                best = cur
            pref[i] = best

        ans = 0
        best = 0
        c = n - 1
        for i in range(n - 1, 0, -1):
            while c - p[c] > i:
                c -= 1
            cur = ((c - i) << 1) + 1
            if cur > best:
                best = cur
            prod = pref[i - 1] * best
            if prod > ans:
                ans = prod

        return ans