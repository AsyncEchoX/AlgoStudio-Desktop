class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def checkValidString(self, text: str) -> bool:  # @5
        low = 0  # @6
        high = 0  # @7
        for ch in text:  # @8
            low += 1 if ch == '(' else -1  # @9
            high += -1 if ch == ')' else 1  # @10
            if high < 0:  # @11
                return False  # @12
            low = max(low, 0)  # @14
        return low == 0  # @16
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "()*", "请对照题目限定的字符范围输入。")
    return s.checkValidString(text)
