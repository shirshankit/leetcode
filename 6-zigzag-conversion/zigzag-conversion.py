class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n = len(s)
        if numRows == 1 or numRows >= n:
            return s

        step = (numRows - 1) << 1
        b = s.encode("ascii")
        out = bytearray(n)

        first = b[::step]
        pos = len(first)
        out[:pos] = first

        for r in range(1, numRows - 1):
            left = b[r::step]
            right = b[step - r :: step]
            end = pos + len(left) + len(right)
            out[pos:end:2] = left
            if right:
                out[pos + 1 : end : 2] = right
            pos = end

        out[pos:] = b[numRows - 1 :: step]
        return out.decode("ascii")