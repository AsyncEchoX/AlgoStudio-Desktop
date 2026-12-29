class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def firstUniqChar(self, text: str) -> str:  # @5
        pos = [0] * 26  # @6
        pos[:] = [-1] * len(pos)  # @7
        for i in range(len(text)):  # @8
            slot = ord(text[i]) - 97  # @9
            if pos[slot] == -1:  # @10
                pos[slot] = i  # @11
            else:  # @12
                pos[slot] = -2  # @13
        best = len(text)  # @16
        for j in pos:  # @17
            if j >= 0:  # @18
                best = min(best, j)  # @19
        if best == len(text):  # @22
            return ' '  # @23
        return text[best]  # @25
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    result=s.firstUniqChar(text)
    return "[空格]" if result==" " else result
