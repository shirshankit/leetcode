class Solution:
    def letterCasePermutation(self, s: str) -> list[str]:
        res: list[str] = []
        chars = list(s)

        def dfs(i: int) -> None:
            if i == len(chars):
                res.append("".join(chars))
                return

            # Branch 1: keep current character as-is
            dfs(i + 1)

            # Branch 2: if letter, flip case and backtrack
            if chars[i].isalpha():
                chars[i] = chars[i].swapcase()
                dfs(i + 1)
                chars[i] = chars[i].swapcase()

        dfs(0)
        return res