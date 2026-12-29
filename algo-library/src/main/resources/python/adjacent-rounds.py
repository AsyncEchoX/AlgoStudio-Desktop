class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def removeDuplicates(self, text: str) -> str:  # @5
        changed = True  # @6
        while changed:  # @7
            changed = False  # @8
            out = []  # @9
            i = 0  # @10
            while i < len(text):  # @11
                if i + 1 < len(text) and text[i] == text[i + 1]:  # @12
                    changed = True  # @13
                    i += 2  # @14
                else:  # @15
                    out.append(text[i])  # @16
                    i += 1  # @17
            text = ''.join(out)  # @20
        return text  # @22
# %%
def solve(data, s):
    text = data.line()
    data.check(0 <= len(text) and len(text) <= 64, "text 长度应在 0 到 64 之间。")
    for symbol in text:
        data.check(symbol in "abcdefghijklmnopqrstuvwxyz", "请对照题目限定的字符范围输入。")
    return s.removeDuplicates(text)
