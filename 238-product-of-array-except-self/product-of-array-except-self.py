from itertools import accumulate, islice
from operator import mul

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        res = list(accumulate(islice(nums, n - 1), mul, initial=1))

        suffix = 1
        for i in range(n - 2, -1, -1):
            suffix *= nums[i + 1]
            res[i] *= suffix

        return res