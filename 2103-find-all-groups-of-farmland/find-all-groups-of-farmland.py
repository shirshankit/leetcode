class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        res: list[list[int]] = []
        prev: list[int] | None = None

        for r, row in enumerate(land):
            c = 0
            while c < n:
                try:
                    c = row.index(1, c)
                except ValueError:
                    break

                try:
                    z = row.index(0, c + 1)
                except ValueError:
                    z = n

                if prev is None or prev[c] == 0:
                    r2 = r
                    while r2 + 1 < m and land[r2 + 1][c]:
                        r2 += 1
                    res.append([r, c, r2, z - 1])

                c = z + 1

            prev = row

        return res