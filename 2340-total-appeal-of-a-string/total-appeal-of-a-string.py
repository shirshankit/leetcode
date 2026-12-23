class Solution:
    def appealSum(self, s: str) -> int:
        last: dict[str, int] = {}
        get = last.get
        cur = total = 0

        for i, ch in enumerate(s, 1):
            cur += i - get(ch, 0)
            last[ch] = i
            total += cur

        return total