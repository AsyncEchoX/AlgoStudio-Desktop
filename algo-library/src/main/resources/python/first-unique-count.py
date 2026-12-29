class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def firstUniqChar(self, text: str) -> str:  # @5
        count = [0] * 26  # @6
        for ch in text:  # @7
            count[ord(ch) - 97] += 1  # @8
        for ch in text:  # @10
            if count[ord(ch) - 97] == 1:  # @11
                return ch  # @12
        return ' '  # @15
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    result=s.firstUniqChar(text)
    return "[空格]" if result==" " else result
