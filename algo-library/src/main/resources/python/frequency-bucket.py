class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def frequencySort(self, text: str) -> str:  # @5
        freq = [0] * 128  # @6
        for ch in text:  # @7
            freq[ord(ch)] += 1  # @8
        n = len(text)  # @10
        buckets = []  # @11
        for i in range(n + 1):  # @12
            buckets.append([])  # @13
        for code in range(128):  # @15
            count = freq[code]  # @16
            if count > 0:  # @17
                buckets[count].append(code)  # @18
        out = []  # @21
        for count in range(n, 0, -1):  # @22
            for code in buckets[count]:  # @23
                out.extend(chr(code) * count)  # @24
        return ''.join(out)  # @27
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 60, "text 长度应在 0 到 60 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", "请对照题目限定的字符范围输入。")
    return s.frequencySort(text)
