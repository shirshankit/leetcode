class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max1 = max2 = 0
        for x in nums:
            if x < 0:
                x = -x
            if x > max2:
                if x > max1:
                    max2 = max1
                    max1 = x
                else:
                    max2 = x
        return max1 * max2 * 100_000