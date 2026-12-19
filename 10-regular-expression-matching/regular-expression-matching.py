class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        n = len(p)
        dp = [False] * (n + 1)
        dp[0] = True

        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[j] = dp[j - 2]

        for ch in s:
            prev_diag = dp[0]
            dp[0] = False
            for j in range(1, n + 1):
                saved = dp[j]
                pj = p[j - 1]
                if pj == "*":
                    prev_p = p[j - 2]
                    dp[j] = dp[j - 2] or (
                        saved and (prev_p == "." or prev_p == ch)
                    )
                else:
                    dp[j] = prev_diag and (pj == "." or pj == ch)
                prev_diag = saved

        return dp[n]