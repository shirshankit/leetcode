class Solution:
    def maxSum(self, nums: list[int]) -> int:
        best = [0] * 10
        ans = -1

        for num in nums:
            max_digit = 0
            x = num
            while x > 0:
                max_digit = max(max_digit, x % 10)
                x //= 10

            if best[max_digit] > 0:
                ans = max(ans, best[max_digit] + num)
            if num > best[max_digit]:
                best[max_digit] = num

        return ans