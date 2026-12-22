class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        if n < 4:
            return []

        nums.sort()
        res: list[list[int]] = []
        last2 = nums[n - 2] + nums[n - 1]
        last3 = nums[n - 3] + last2

        for i in range(n - 3):
            a = nums[i]
            if i > 0 and a == nums[i - 1]:
                continue
            if a + nums[i + 1] + nums[i + 2] + nums[i + 3] > target:
                break
            if a + last3 < target:
                continue

            for j in range(i + 1, n - 2):
                b = nums[j]
                if j > i + 1 and b == nums[j - 1]:
                    continue
                ab = a + b
                if ab + nums[j + 1] + nums[j + 2] > target:
                    break
                if ab + last2 < target:
                    continue

                need = target - ab
                l, r = j + 1, n - 1
                while l < r:
                    s = nums[l] + nums[r]
                    if s < need:
                        l += 1
                    elif s > need:
                        r -= 1
                    else:
                        c, d = nums[l], nums[r]
                        res.append([a, b, c, d])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == c:
                            l += 1
                        while l < r and nums[r] == d:
                            r -= 1

        return res