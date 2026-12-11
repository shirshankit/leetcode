class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        dp0 = 0  # Longest prefix of s matched with 0 replacements
        dp1 = 0  # Longest prefix of s matched with at most 1 replacement

        for c in t:
            next_dp1 = dp1 + 1 if dp1 < n and s[dp1] == c else dp1
            if dp0 < n and dp0 + 1 > next_dp1:
                next_dp1 = dp0 + 1

            if dp0 < n and s[dp0] == c:
                dp0 += 1

            dp1 = next_dp1
            if dp1 == n:
                return True

        return dp1 == n