class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m < 2 or n < 3:
            return 0

        def count(rows) -> int:
            it = iter(rows)
            prev = next(it)
            total = 0

            for row in it:
                curr = [row[0]] + [
                    ((a if a < b else b) + 1 if mid else 1) if val else 0
                    for val, a, mid, b in zip(row[1:-1], prev, prev[1:], prev[2:])
                ] + [row[-1]]
                total += sum(curr) - sum(row)
                prev = curr

            return total

        return count(grid) + count(reversed(grid))