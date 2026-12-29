class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestPalindrome(self, text: str) -> int:  # @5
        pending = set()  # @6
        result = 0  # @7
        for ch in text:  # @8
            if ch in pending:  # @9
                pending.discard(ch)  # @10
                result += 2  # @11
            else:  # @12
                pending.add(ch)  # @13
        if len(pending) > 0:  # @16
            result += 1  # @17
        return result  # @19
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ", "请对照题目限定的字符范围输入。")
    return s.longestPalindrome(text)
