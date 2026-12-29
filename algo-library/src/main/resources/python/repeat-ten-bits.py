class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findRepeatedDnaSequences(self, text: str) -> list[str]:  # @5
        alphabet = "ACGT"  # @6
        mask = (1 << 20) - 1  # @7
        code = 0  # @8
        count = {}  # @9
        result = []  # @10
        for i in range(len(text)):  # @11
            value = alphabet.find(text[i])  # @12
            code = ((code << 2) | value) & mask  # @13
            if i >= 9:  # @14
                count[code] = count.get(code, 0) + 1  # @15
                if count[code] == 2:  # @16
                    result.append(text[i - 9:i + 1])  # @17
        return result  # @21
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "ACGT", "请对照题目限定的字符范围输入。")
    return s.findRepeatedDnaSequences(text)
