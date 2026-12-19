class Solution:
    def kidsWithCandies(
        self, candies: list[int], extraCandies: int
    ) -> list[bool]:
        threshold = max(candies) - extraCandies
        return [c >= threshold for c in candies]