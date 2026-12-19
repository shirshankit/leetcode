class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        if n == 0:
            return True
        m = len(flowerbed)
        if n > ((m + 1) >> 1):
            return False

        index = flowerbed.index
        prev = -2
        while True:
            try:
                pos = index(1, prev + 2)
            except ValueError:
                break
            n -= (pos - prev - 2) >> 1
            if n <= 0:
                return True
            prev = pos

        return n <= ((m - prev - 1) >> 1)