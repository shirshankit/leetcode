from collections import deque

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        m, n = len(grid), len(grid[0])
        m1, n1 = m - 1, n - 1
        islands = 0
        q: deque[tuple[int, int]] = deque()
        append = q.append
        popleft = q.popleft

        for r in range(m):
            row = grid[r]
            c = 0
            while c < n:
                try:
                    c = row.index("1", c)
                except ValueError:
                    break

                islands += 1
                row[c] = "0"
                append((r, c))

                while q:
                    cr, cc = popleft()
                    if cr > 0 and grid[cr - 1][cc] == "1":
                        grid[cr - 1][cc] = "0"
                        append((cr - 1, cc))
                    if cr < m1 and grid[cr + 1][cc] == "1":
                        grid[cr + 1][cc] = "0"
                        append((cr + 1, cc))
                    crow = grid[cr]
                    if cc > 0 and crow[cc - 1] == "1":
                        crow[cc - 1] = "0"
                        append((cr, cc - 1))
                    if cc < n1 and crow[cc + 1] == "1":
                        crow[cc + 1] = "0"
                        append((cr, cc + 1))

                c += 1

        return islands