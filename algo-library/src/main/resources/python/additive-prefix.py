class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isAdditiveNumber(self, text: str) -> bool:  # @5
        valid = self.extend(text, 0, 0, 0, 0)  # @6
        return valid  # @7

    def extend(self, text: str, start: int, count: int, a: int, b: int) -> bool:  # @10
        if start == len(text):  # @11
            return count >= 3  # @12
        value = 0  # @14
        for end in range(start, min(len(text), start + 18)):  # @15
            if end > start and text[start] == '0':  # @16
                break  # @17
            if count < 2 and len(text) - end - 1 < end - start + 1:  # @19
                break  # @20
            value = value * 10 + int(text[end])  # @22
            if count >= 2 and value < a + b:  # @23
                continue  # @24
            if count >= 2 and value > a + b:  # @26
                break  # @27
            ok = self.extend(text, end + 1, count + 1, b, value)  # @29
            if ok:  # @30
                return True  # @31
        return False  # @34
# %%
def solve(data, s):
    text = data.line()
    data.check(3 <= len(text) and len(text) <= 35, "text 长度应在 3 到 35 之间。")
    for symbol in text:
        data.check(symbol in "0123456789", "请对照题目限定的字符范围输入。")
    return s.isAdditiveNumber(text)
