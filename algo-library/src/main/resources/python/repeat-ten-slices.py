class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findRepeatedDnaSequences(self, text: str) -> list[str]:  # @5
        seen = set()  # @6
        emitted = set()  # @7
        result = []  # @8
        for i in range(len(text) - 9):  # @9
            token = text[i:i + 10]  # @10
            if token in seen and token not in emitted:  # @11
                result.append(token)  # @12
                emitted.add(token)  # @13
            seen.add(token)  # @15
        return result  # @17
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "ACGT", "请对照题目限定的字符范围输入。")
    return s.findRepeatedDnaSequences(text)
