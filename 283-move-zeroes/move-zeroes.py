class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        try:
            write = nums.index(0)
        except ValueError:
            pass
        else:
            for read in range(write + 1, len(nums)):
                x = nums[read]
                if x:
                    nums[write] = x
                    nums[read] = 0
                    write += 1