from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def firstUniqChar(self, text: str) -> int:  # @5
        counts = [0] * 26  # @6
        pending = deque()  # @7
        for i in range(len(text)):  # @8
            code = ord(text[i]) - ord('a')  # @9
            counts[code] += 1  # @10
            if counts[code] == 1:  # @11
                pending.append(i)  # @12
            while len(pending) > 0 and counts[ord(text[pending[0]]) - ord('a')] > 1:  # @14
                pending.popleft()  # @15
        if len(pending) == 0:  # @18
            return -1  # @19
        return pending[0]  # @21
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.firstUniqChar(text)
