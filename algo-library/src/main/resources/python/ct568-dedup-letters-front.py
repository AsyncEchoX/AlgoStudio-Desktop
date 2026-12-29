class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicateLetters(self, text: str) -> str:  # @5
        last = [0] * 26  # @6
        last[:] = [-1] * len(last)  # @7
        for i in range(len(text)):  # @8
            last[ord(text[i]) - ord('a')] = i  # @9
        start = 0  # @11
        out = []  # @12
        while start < len(text):  # @13
            end = len(text)  # @14
            for pos in last:  # @15
                if pos >= 0:  # @16
                    end = min(end, pos)  # @17
            if end == len(text):  # @20
                break  # @21
            best = -1  # @23
            for i in range(start, end + 1):  # @24
                if last[ord(text[i]) - ord('a')] >= 0 and (best < 0 or text[i] < text[best]):  # @25
                    best = i  # @26
            out.append(text[best])  # @29
            last[ord(text[best]) - ord('a')] = -1  # @30
            start = best + 1  # @31
        return ''.join(out)  # @33
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.removeDuplicateLetters(text)
