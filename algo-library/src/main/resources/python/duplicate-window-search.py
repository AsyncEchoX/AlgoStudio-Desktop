class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def longestDupSubstring(self, text: str) -> str:  # @5
        left = 1  # @6
        right = len(text) + 1  # @7
        start = 0  # @8
        while left < right:  # @9
            mid = left + (right - left) // 2  # @10
            pos = self.scan(text, mid)  # @11
            if pos >= 0:  # @12
                left = mid + 1  # @13
                start = pos  # @14
            else:  # @15
                right = mid  # @16
        return text[start:start + left - 1]  # @19

    def scan(self, text: str, width: int) -> int:  # @22
        mod = 1000000007  # @23
        power = 1  # @24
        for i in range(width):  # @25
            power = power * 31 % mod  # @26
        code = 0  # @28
        positions = {}  # @29
        best = -1  # @30
        for i in range(len(text)):  # @31
            code = (code * 31 + (ord(text[i]) - ord('a') + 1)) % mod  # @32
            if i >= width:  # @33
                code = (code + mod - (ord(text[i - width]) - ord('a') + 1) * power % mod) % mod  # @34
            if i + 1 < width:  # @36
                continue  # @37
            j = i + 1 - width  # @39
            if code not in positions:  # @40
                positions[code] = []  # @41
            for old in positions[code]:  # @43
                if text[old:old + width] == text[j:j + width]:  # @44
                    best = old if best < 0 else min(best, old)  # @45
                    break  # @46
            positions[code].append(j)  # @49
        return best  # @51
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 24, "text 长度应在 0 到 24 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.longestDupSubstring(text)
