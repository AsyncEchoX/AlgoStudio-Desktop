class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def repeatedSubstringPattern(self, text: str) -> bool:  # @5
        n = len(text)  # @6
        for length in range(1, n // 2 + 1):  # @7
            if n % length != 0:  # @8
                continue  # @9
            valid = True  # @11
            for i in range(length, n):  # @12
                if text[i] != text[i % length]:  # @13
                    valid = False  # @14
                    break  # @15
            if valid:  # @18
                return True  # @19
        return False  # @22
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 80, "text 长度应在 1 到 80 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.repeatedSubstringPattern(text)
