class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        b1 = s1.encode("ascii")
        b2 = s2.encode("ascii")
        n1, n2 = len(b1), len(b2)

        def suffix_bounds(b: bytes, n: int) -> tuple[list[int], list[int]]:
            mn = [0] * (n + 1)
            mx = [0] * (n + 1)
            for i in range(n - 1, -1, -1):
                c = b[i]
                if c < 58:
                    mn[i] = (c - 48) + mn[i + 1]
                    val = 0
                    k = i
                    while k < n and b[k] < 58:
                        val = val * 10 + (b[k] - 48)
                        k += 1
                    mx[i] = val + mx[k]
                else:
                    mn[i] = 1 + mn[i + 1]
                    mx[i] = 1 + mx[i + 1]
            return mn, mx

        mn1, mx1 = suffix_bounds(b1, n1)
        mn2, mx2 = suffix_bounds(b2, n2)

        stride = n2 + 1
        visited: set[int] = set()

        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0
            if diff < mn2[j] - mx1[i] or diff > mx2[j] - mn1[i]:
                return False

            key = ((i * stride + j) << 11) | (diff + 999)
            if key in visited:
                return False
            visited.add(key)

            if diff == 0:
                c1 = b1[i]
                if c1 < 58:
                    val = 0
                    k = i
                    while k < n1 and b1[k] < 58:
                        val = val * 10 + (b1[k] - 48)
                        k += 1
                        if dfs(k, j, val):
                            return True
                    return False
                c2 = b2[j]
                if c2 < 58:
                    val = 0
                    k = j
                    while k < n2 and b2[k] < 58:
                        val = val * 10 + (b2[k] - 48)
                        k += 1
                        if dfs(i, k, -val):
                            return True
                    return False
                return c1 == c2 and dfs(i + 1, j + 1, 0)

            if diff < 0:
                if b1[i] < 58:
                    val = 0
                    k = i
                    while k < n1 and b1[k] < 58:
                        val = val * 10 + (b1[k] - 48)
                        k += 1
                        if dfs(k, j, diff + val):
                            return True
                    return False
                return dfs(i + 1, j, diff + 1)

            if b2[j] < 58:
                val = 0
                k = j
                while k < n2 and b2[k] < 58:
                    val = val * 10 + (b2[k] - 48)
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False
            return dfs(i, j + 1, diff - 1)

        return dfs(0, 0, 0)