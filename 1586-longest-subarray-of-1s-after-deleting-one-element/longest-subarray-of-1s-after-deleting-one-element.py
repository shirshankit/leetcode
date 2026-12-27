class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        prev = cur = best = 0
        for x in nums:
            if x:
                cur += 1
            else:
                s = prev + cur
                if s > best:
                    best = s
                prev = cur
                cur = 0

        s = prev + cur
        if s > best:
            best = s

        n = len(nums)
        return n - 1 if best == n else best
        