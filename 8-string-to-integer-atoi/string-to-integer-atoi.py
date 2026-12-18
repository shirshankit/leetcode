class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0
        while i < n and s[i] == " ":
            i += 1
        if i == n:
            return 0

        sign = 1
        if s[i] == "-":
            sign = -1
            i += 1
        elif s[i] == "+":
            i += 1

        res = 0
        limit_rem = 7 if sign == 1 else 8
        clamp = 2147483647 if sign == 1 else -2147483648

        while i < n:
            d = ord(s[i]) - 48
            if d < 0 or d > 9:
                break
            if res > 214748364 or (res == 214748364 and d >= limit_rem):
                return clamp
            res = res * 10 + d
            i += 1

        return res if sign == 1 else -res