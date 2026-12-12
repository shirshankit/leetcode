class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        if not restrictions:
            return [True] * len(requests)

        parent = list(range(n))
        size = [1] * n
        members = [1 << i for i in range(n)]
        banned = [0] * n

        for x, y in restrictions:
            banned[x] |= members[y]
            banned[y] |= members[x]

        ans: list[bool] = []
        append = ans.append

        for u, v in requests:
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]

            if u == v:
                append(True)
                continue

            if members[u] & banned[v]:
                append(False)
                continue

            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            members[u] |= members[v]
            banned[u] |= banned[v]
            append(True)

        return ans