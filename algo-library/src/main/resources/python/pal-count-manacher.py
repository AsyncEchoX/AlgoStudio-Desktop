class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countSubstrings(self, text: str) -> int:  # @5
        builder = []  # @6
        builder.append('#')  # @7
        for ch in text:  # @8
            builder.append(ch)  # @9
            builder.append('#')  # @10
        padded = ''.join(builder)  # @12
        radius = [0] * (len(padded))  # @13
        center = 0  # @14
        right = 0  # @15
        total = 0  # @16
        for i in range(len(padded)):  # @17
            if i < right:  # @18
                mirror = 2 * center - i  # @19
                radius[i] = min(right - i, radius[mirror])  # @20
            left = i - radius[i] - 1  # @22
            end = i + radius[i] + 1  # @23
            while left >= 0 and end < len(padded) and padded[left] == padded[end]:  # @24
                radius[i] += 1  # @25
                left -= 1  # @26
                end += 1  # @27
            if i + radius[i] > right:  # @29
                center = i  # @30
                right = i + radius[i]  # @31
            total += (radius[i] + 1) // 2  # @33
        return total  # @35
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 48, "text 长度应在 0 到 48 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.countSubstrings(text)
