class Solution:
    _IS_VOWEL = bytearray(128)
    for _ch in b"aeiouAEIOU":
        _IS_VOWEL[_ch] = 1

    def reverseVowels(self, s: str) -> str:
        buf = bytearray(s, "ascii")
        is_v = self._IS_VOWEL
        l, r = 0, len(buf) - 1

        while l < r:
            while l < r and not is_v[buf[l]]:
                l += 1
            while l < r and not is_v[buf[r]]:
                r -= 1
            if l < r:
                buf[l], buf[r] = buf[r], buf[l]
                l += 1
                r -= 1

        return buf.decode("ascii")