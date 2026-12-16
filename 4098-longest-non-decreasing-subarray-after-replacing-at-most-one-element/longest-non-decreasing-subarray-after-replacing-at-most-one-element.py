class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        it = iter(nums)
        prev2 = next(it)
        prev1 = next(it)

        ans = 2
        prev_dp0 = 1
        dp0 = 2 if prev2 <= prev1 else 1
        dp1 = 2

        for x in it:
            if dp0 + 1 > ans:
                ans = dp0 + 1

            new_dp1 = dp1 + 1 if prev1 <= x else 2
            if prev2 <= x and prev_dp0 + 2 > new_dp1:
                new_dp1 = prev_dp0 + 2

            new_dp0 = dp0 + 1 if prev1 <= x else 1

            if new_dp1 > ans:
                ans = new_dp1

            prev_dp0 = dp0
            dp0 = new_dp0
            dp1 = new_dp1
            prev2 = prev1
            prev1 = x

        return ans