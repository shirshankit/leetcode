class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        if x < 10:
            return True
        if x % 10 == 0:
            return False

        rev = 0
        while x > rev:
            x, d = divmod(x, 10)
            rev = rev * 10 + d

        return x == rev or x == rev // 10