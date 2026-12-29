class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestSubstring(self, text: str, k: int) -> int:  # @5
        best = self.splitRange(text, 0, len(text), k)  # @6
        return best  # @7

    def splitRange(self, text: str, start: int, end: int, k: int) -> int:  # @10
        if end - start < k:  # @11
            return 0  # @12
        freq = [0] * 26  # @14
        for i in range(start, end):  # @15
            freq[ord(text[i]) - ord('a')] += 1  # @16
        left = start  # @18
        best = 0  # @19
        for i in range(start, end):  # @20
            if freq[ord(text[i]) - ord('a')] < k:  # @21
                length = self.splitRange(text, left, i, k)  # @22
                best = max(best, length)  # @23
                left = i + 1  # @24
        if left == start:  # @27
            return end - start  # @28
        tail = self.splitRange(text, left, end, k)  # @30
        return max(best, tail)  # @31
# %%
def solve(data, s):
    text = data.line()
    k = data.num()
    data.check(0 <= len(text) and len(text) <= 36, "text 长度应在 0 到 36 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    data.check(1 <= k and k <= 1000, "k 取值为 1 至 1000。")
    return s.longestSubstring(text, k)
