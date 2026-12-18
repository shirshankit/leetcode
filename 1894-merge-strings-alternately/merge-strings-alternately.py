class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        b1 = word1.encode("ascii")
        b2 = word2.encode("ascii")
        m, n = len(b1), len(b2)
        k = m if m < n else n
        two_k = k << 1

        out = bytearray(m + n)
        out[0:two_k:2] = b1[:k]
        out[1:two_k:2] = b2[:k]
        if m > k:
            out[two_k:] = b1[k:]
        elif n > k:
            out[two_k:] = b2[k:]

        return out.decode("ascii")