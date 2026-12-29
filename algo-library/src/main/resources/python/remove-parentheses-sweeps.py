class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minRemoveToMakeValid(self, text: str) -> str:  # @5
        first = []  # @6
        balance = 0  # @7
        for ch in text:  # @8
            if ch == '(':  # @9
                balance += 1  # @10
            if ch == ')':  # @12
                if balance == 0:  # @13
                    continue  # @14
                balance -= 1  # @16
            first.append(ch)  # @18
        out = []  # @20
        balance = 0  # @21
        for i in range(len(first) - 1, -1, -1):  # @22
            ch = first[i]  # @23
            if ch == ')':  # @24
                balance += 1  # @25
            if ch == '(':  # @27
                if balance == 0:  # @28
                    continue  # @29
                balance -= 1  # @31
            out.append(ch)  # @33
        return ''.join(out)[::-1]  # @35
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz()", "请对照题目限定的字符范围输入。")
    return s.minRemoveToMakeValid(text)
