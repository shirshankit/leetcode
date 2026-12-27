class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        rem = sum(nums)
        for i, x in enumerate(nums):
            if rem == x:
                return i
            rem -= x + x
        return -1