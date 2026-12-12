class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        m = len(requests)
        if not restrictions:
            return [True] * m

        parent = list(range(n))
        size = [1] * n
        mask = [0] * n

        bit = 1
        for x, y in restrictions:
            mask[x] |= bit
            mask[y] |= bit
            bit <<= 1

        ans = [True] * m
        for i, (u, v) in enumerate(requests):
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]

            if u == v:
                continue

            mu, mv = mask[u], mask[v]
            if mu and mv and (mu & mv):
                ans[i] = False
                continue

            if size[u] < size[v]:
                u, v = v, u
                mu, mv = mv, mu

            parent[v] = u
            size[u] += size[v]
            if mv:
                mask[u] = (mu | mv) if mu else mv
                mask[v] = 0

        return ans