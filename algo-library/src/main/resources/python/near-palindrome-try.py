class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def validPalindrome(self, text: str) -> bool:  # @5
        if text == text[::-1]:  # @6
            return True  # @7
        for i in range(len(text)):  # @9
            candidate = text[:i] + text[i + 1:]  # @10
            if candidate == candidate[::-1]:  # @11
                return True  # @12
        return False  # @15
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.validPalindrome(text)
