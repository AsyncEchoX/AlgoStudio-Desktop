class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def compress(self, letters: list[str]) -> int:  # @5
        out = []  # @6
        start = 0  # @7
        for i in range(len(letters)):  # @8
            if i + 1 < len(letters) and letters[i] == letters[i + 1]:  # @9
                continue  # @10
            out.append(letters[i])  # @12
            count = i - start + 1  # @13
            if count > 1:  # @14
                digits = str(count)  # @15
                for ch in digits:  # @16
                    out.append(ch)  # @17
            start = i + 1  # @20
        for i in range(len(out)):  # @22
            letters[i] = out[i]  # @23
        return len(out)  # @25
# %%
def solve(data, s):
    letters = list(data.line())
    data.check(1 <= len(letters) and len(letters) <= 100, "letters 长度应在 1 到 100 之间。")
    for symbol in letters:
        data.check(32 <= ord(symbol) and ord(symbol) <= 126, "请对照题目限定的字符范围输入。")
    size = s.compress(letters)
    return [size, ''.join(letters[:size])]
