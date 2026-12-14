class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        m, n = len(matrix), len(matrix[0])
        prev = matrix[0]
        total = sum(prev)

        for r in range(1, m):
            row = matrix[r]
            left = row[0]
            total += left
            for c in range(1, n):
                if row[c]:
                    if left:
                        a = prev[c]
                        if a < left:
                            left = a
                        d = prev[c - 1]
                        if d < left:
                            left = d
                        left += 1
                        row[c] = left
                    else:
                        left = 1
                    total += left
                else:
                    left = 0
            prev = row

        return total