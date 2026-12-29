class Solution:  # @4 封装本题解法。
    def letterCasePermutation(self, s):  # @5
        k = 0  # @6
        for c in s:  # @7
            if c.isalpha():  # @8
                k += 1  # @9
        out = []  # @12
        for mask in range(1 << k):  # @13
            bit = k  # @14
            text = list(s)  # @15
            for i in range(len(text)):  # @16
                if text[i].isalpha():  # @17
                    bit -= 1  # @18
                    text[i] = text[i].lower() if mask & (1 << bit) else text[i].upper()  # @19
            out.append("".join(text))  # @22
        return out  # @24
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=8 and a.isascii() and a.isalnum(),"请输入 1 至 8 个字母和数字。")
    return s.letterCasePermutation(a)
