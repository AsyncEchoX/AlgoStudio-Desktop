class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countSubstrings(self, text: str) -> int:  # @5
        total = 0  # @6
        for center in range(2 * len(text) - 1):  # @7
            left = center // 2  # @8
            right = left + center % 2  # @9
            while left >= 0 and right < len(text) and text[left] == text[right]:  # @10
                total += 1  # @11
                left -= 1  # @12
                right += 1  # @13
        return total  # @16
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 48, "text 长度应在 0 到 48 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.countSubstrings(text)
