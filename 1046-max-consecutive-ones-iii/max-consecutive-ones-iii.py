class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        l = 0
        for x in nums:
            if not x:
                k -= 1
            if k < 0:
                if not nums[l]:
                    k += 1
                l += 1
        return len(nums) - l