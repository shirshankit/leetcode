class Solution:
    def minimumLengthEncoding(self, words: list[str]) -> int:
        good = set(words)
        discard = good.discard

        for w in tuple(good):
            if w in good:
                for i in range(1, len(w)):
                    discard(w[i:])

        return sum(map(len, good)) + len(good)