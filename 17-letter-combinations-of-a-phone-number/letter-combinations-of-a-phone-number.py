from itertools import product

class Solution:
    _MAP = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz",
    }

    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        return list(map("".join, product(*(self._MAP[d] for d in digits))))