class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        result = []
        while words:
            result.append(words.pop())
        return " ".join(result)