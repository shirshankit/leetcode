class Solution:
    def reverse(self, x: int) -> int:
        if x == -2147483648:
            return 0

        if x < 0:
            sign = -1
            x = -x
            limit_rem = 8
        else:
            sign = 1
            limit_rem = 7

        rev = 0
        while x:
            x, d = divmod(x, 10)
            if rev > 214748364 or (rev == 214748364 and d > limit_rem):
                return 0
            rev = rev * 10 + d

        return rev * sign