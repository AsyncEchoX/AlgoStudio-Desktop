class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reorganizeString(self, text: str) -> str:  # @5
        n = len(text)  # @6
        counts = [0] * 26  # @7
        for ch in text:  # @8
            counts[ord(ch) - ord('a')] += 1  # @9
        best = 0  # @11
        for code in range(26):  # @12
            if counts[code] > counts[best]:  # @13
                best = code  # @14
        if counts[best] * 2 > n + 1:  # @17
            return ""  # @18
        out = ['\0'] * n  # @20
        pos = 0  # @21
        for turn in range(27):  # @22
            code = best if turn == 0 else turn - 1  # @23
            while counts[code] > 0:  # @24
                if pos >= n:  # @25
                    pos = 1  # @26
                out[pos] = chr(ord('a') + code)  # @28
                pos += 2  # @29
                counts[code] -= 1  # @30
        return ''.join(out)  # @33
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) and len(text) <= 50, "text 长度应在 1 到 50 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.reorganizeString(text)
