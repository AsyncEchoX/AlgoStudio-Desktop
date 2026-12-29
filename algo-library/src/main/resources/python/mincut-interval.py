class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minCut(self, text: str) -> int:  # @5
        n = len(text)  # @6
        if n == 0:  # @7
            return 0  # @8
        pal = [[False] * n for _ in range(n)]  # @10
        parts = [0] * (n + 1)  # @11
        for right in range(n):  # @12
            parts[right + 1] = right + 1  # @13
            for left in range(right + 1):  # @14
                pal[left][right] = text[left] == text[right] and (right - left < 2 or pal[left + 1][right - 1])  # @15
                if pal[left][right]:  # @16
                    parts[right + 1] = min(parts[right + 1], parts[left] + 1)  # @17
        return parts[n] - 1  # @21
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 32, "text 长度应在 0 到 32 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.minCut(text)
