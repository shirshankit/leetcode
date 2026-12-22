class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        max_h = max(height)
        best = 0

        while l < r:
            if (r - l) * max_h <= best:
                break

            hl = height[l]
            hr = height[r]
            if hl < hr:
                area = (r - l) * hl
                if area > best:
                    best = area
                l += 1
                while l < r and height[l] <= hl:
                    l += 1
            elif hr < hl:
                area = (r - l) * hr
                if area > best:
                    best = area
                r -= 1
                while l < r and height[r] <= hr:
                    r -= 1
            else:
                area = (r - l) * hl
                if area > best:
                    best = area
                l += 1
                r -= 1
                while l < r and height[l] <= hl:
                    l += 1
                while l < r and height[r] <= hr:
                    r -= 1

        return best