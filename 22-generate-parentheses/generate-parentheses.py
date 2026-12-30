class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        dp: list[list[str]] = [[""]]
        for total in range(1, n + 1):
            layer: list[str] = []
            for inside in range(total):
                outer = dp[total - 1 - inside]
                layer += [f"({a}){b}" for a in dp[inside] for b in outer]
            dp.append(layer)
        return dp[n]