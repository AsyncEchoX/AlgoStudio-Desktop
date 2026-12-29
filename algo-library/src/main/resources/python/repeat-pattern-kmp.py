class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def repeatedSubstringPattern(self, text: str) -> bool:  # @5
        n = len(text)  # @6
        prefix = [0] * n  # @7
        j = 0  # @8
        for i in range(1, n):  # @9
            while j > 0 and text[i] != text[j]:  # @10
                j = prefix[j - 1]  # @11
            if text[i] == text[j]:  # @13
                j += 1  # @14
            prefix[i] = j  # @16
        period = n - prefix[n - 1]  # @18
        return period < n and n % period == 0  # @19
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 80, "text 长度应在 1 到 80 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.repeatedSubstringPattern(text)
