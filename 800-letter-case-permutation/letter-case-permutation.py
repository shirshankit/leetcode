class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res = [""]
        i, n = 0, len(s)

        while i < n:
            if s[i].isalpha():
                c1, c2 = s[i], s[i].swapcase()
                res = [p + c1 for p in res] + [p + c2 for p in res]
                i += 1
            else:
                j = i
                while j < n and not s[j].isalpha():
                    j += 1
                chunk = s[i:j]
                res = [p + chunk for p in res]
                i = j

        return res