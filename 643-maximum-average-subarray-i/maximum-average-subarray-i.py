from itertools import islice

class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        cur = best = sum(islice(nums, k))
        for out_val, in_val in zip(nums, islice(nums, k, None)):
            cur += in_val - out_val
            if cur > best:
                best = cur
        return best / k