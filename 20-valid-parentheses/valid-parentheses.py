class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) & 1:
            return False

        pairs = {")": "(", "]": "[", "}": "{"}
        openers = "([{"
        stack: list[str] = []
        append = stack.append
        pop = stack.pop

        for ch in s:
            if ch in openers:
                append(ch)
            elif not stack or pop() != pairs[ch]:
                return False

        return not stack