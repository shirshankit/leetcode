class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        b = bytearray(s, "ascii")
        total = 0
        for i in range(len(b) - 1, -1, -1):
            total = (total + shifts[i]) % 26
            c = b[i] + total
            if c > 122:
                c -= 26
            b[i] = c
        return b.decode("ascii")