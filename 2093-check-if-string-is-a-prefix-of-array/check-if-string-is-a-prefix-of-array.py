class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        i = 0
        startswith = s.startswith

        for w in words:
            if not startswith(w, i):
                return False
            i += len(w)
            if i == n:
                return True

        return False