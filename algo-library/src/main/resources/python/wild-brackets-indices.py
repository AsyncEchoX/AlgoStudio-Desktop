class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def checkValidString(self, text: str) -> bool:  # @5
        openings = []  # @6
        stars = []  # @7
        for i in range(len(text)):  # @8
            if text[i] == '(':  # @9
                openings.append(i)  # @10
                continue  # @11
            if text[i] == '*':  # @13
                stars.append(i)  # @14
                continue  # @15
            if len(openings) > 0:  # @17
                openings.pop()  # @18
            else:  # @19
                if len(stars) == 0:  # @20
                    return False  # @21
                stars.pop()  # @23
        while len(openings) > 0:  # @26
            if len(stars) == 0 or openings[-1] > stars[-1]:  # @27
                return False  # @28
            stars.pop()  # @30
            openings.pop()  # @31
        return True  # @33
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "()*", "请对照题目限定的字符范围输入。")
    return s.checkValidString(text)
